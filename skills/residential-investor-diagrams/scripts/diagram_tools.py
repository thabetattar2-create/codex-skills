"""Portable helpers for registered residential diagram plates, not geometry generation."""
import argparse,json,math
from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter

def destination(path,overwrite=False):
    p=Path(path)
    if p.exists() and not overwrite:raise ValueError(f'Output exists: {p}; choose a new name or --overwrite')
    p.parent.mkdir(parents=True,exist_ok=True)
    return p

def save_record(path,data,overwrite):
    p=destination(path,overwrite);p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')

def protect_sources(inputs,outputs):
    src={Path(p).resolve()for p in inputs};out=[Path(p).resolve()for p in outputs]
    if len(set(out))!=len(out)or any(p in src for p in out):
        raise ValueError('Output/record paths must be distinct and must never overwrite input sources.')

def compose(a):
    protect_sources([a.background,a.model,a.mask],[a.out,a.record])
    out=destination(a.out,a.overwrite);destination(a.record,a.overwrite)
    bg=Image.open(a.background).convert('RGB');native_bg=bg.size
    model=Image.open(a.model)
    if 'A'not in model.getbands():raise ValueError('Model needs an actual alpha channel (RGBA PNG).')
    model=model.convert('RGBA');raw_mask=Image.open(a.mask);mask=raw_mask.convert('L')
    if 'A'in raw_mask.getbands():
        gray=np.asarray(mask,dtype=np.float32)*np.asarray(raw_mask.getchannel('A'),dtype=np.float32)/255
        mask=Image.fromarray(gray.astype('uint8'))
    if mask.size!=model.size:raise ValueError('Mask and model must have identical resolution/camera.')
    if bg.size!=model.size:
        if not a.allow_background_resize:raise ValueError('Background size differs; explicitly allow a documented resize.')
        if abs(bg.width/bg.height-model.width/model.height)>.002:raise ValueError('Aspect ratios differ; fix registration instead of stretching.')
        bg=bg.resize(model.size,Image.Resampling.LANCZOS)
    if not 0<=a.inactive<=1 or not 0<=a.halo<=1:raise ValueError('inactive and halo must be in [0,1]')
    b=np.asarray(bg,dtype=np.float32)
    if a.grade_night:
        lum=b[:,:,0]*.2126+b[:,:,1]*.7152+b[:,:,2]*.0722
        lamps=np.clip((b[:,:,0]-b[:,:,2]-15)/45,0,1)*np.clip((lum-75)/75,0,1)
        b*= (.64+.28*lamps)[...,None]
    m=np.asarray(mask,dtype=np.float32)/255
    arr=np.asarray(model,dtype=np.float32).copy();arr[:,:,:3]*=(a.inactive+(1-a.inactive)*m)[...,None]
    base=Image.fromarray(np.clip(b,0,255).astype('uint8')).convert('RGBA')
    base.alpha_composite(Image.fromarray(np.clip(arr,0,255).astype('uint8')))
    rgb=np.asarray(base.convert('RGB'),dtype=np.float32)
    lit=np.clip(rgb*1.16,0,255)*.88+np.array([244,213,167],dtype=np.float32)*.12
    rgb=rgb*(1-m[...,None])+lit*m[...,None]
    radius=5*model.width/3462
    blurred=np.asarray(mask.filter(ImageFilter.GaussianBlur(radius)),dtype=np.float32)/255
    rgb+=np.maximum(blurred-m,0)[...,None]*a.halo*np.array([176,127,69],dtype=np.float32)
    result=Image.fromarray(np.clip(rgb,0,255).astype('uint8'))
    if out.suffix.lower() in ['.jpg','.jpeg']:result.save(out,quality=96,subsampling=0)
    else:result.save(out)
    rec=dict(operation='compose',background=str(Path(a.background)),model=str(Path(a.model)),mask=str(Path(a.mask)),native_background=list(native_bg),native_model=list(model.size),output=list(result.size),background_resized=native_bg!=model.size,geometry_transformed=False,inactive=a.inactive,halo=a.halo,background_night_grade_applied=a.grade_night,mask_method='Provided mask; actual ID provenance must be verified by producer')
    save_record(a.record,rec,a.overwrite);return rec

def register(a):
    import cv2
    protect_sources([a.guide,a.generated,a.exclude],[a.out,a.record])
    out=destination(a.out,a.overwrite);destination(a.record,a.overwrite)
    guide=np.asarray(Image.open(a.guide).convert('RGB'));gen=np.asarray(Image.open(a.generated).convert('RGB'))
    native=list(Image.open(a.generated).size);h,w=guide.shape[:2]
    if abs(native[0]/native[1]-w/h)>.002:raise ValueError('Generated plate aspect differs; make a matching camera plate first.')
    gen=cv2.resize(gen,(w,h),interpolation=cv2.INTER_LANCZOS4)
    ex=Image.open(a.exclude).convert('L')
    if abs(ex.width/ex.height-w/h)>.002:raise ValueError('Exclude mask aspect differs from guide.')
    ex=np.asarray(ex.resize((w,h),Image.Resampling.NEAREST))
    allowed=np.where(ex<128,255,0).astype('uint8')
    sift=cv2.SIFT_create(nfeatures=14000)
    kg,dg=sift.detectAndCompute(cv2.cvtColor(guide,cv2.COLOR_RGB2GRAY),allowed)
    kn,dn=sift.detectAndCompute(cv2.cvtColor(gen,cv2.COLOR_RGB2GRAY),None)
    if dg is None or dn is None:raise ValueError('No stable image descriptors. Check source/guide.')
    pairs=cv2.BFMatcher().knnMatch(dn,dg,k=2)
    good=[p[0] for p in pairs if len(p)==2 and p[0].distance<a.ratio*p[1].distance]
    if len(good)<a.min_inliers:raise ValueError(f'Only {len(good)} good matches; do not alter CAD to compensate.')
    src=np.float32([kn[m.queryIdx].pt for m in good]);dst=np.float32([kg[m.trainIdx].pt for m in good])
    mat,inside=cv2.findHomography(src,dst,cv2.RANSAC,3)
    if mat is None or inside is None:raise ValueError('No stable homography.')
    keep=inside[:,0].astype(bool);nin=int(keep.sum())
    if nin<a.min_inliers:raise ValueError(f'Only {nin} inliers; regenerate/fix the plate.')
    error=np.linalg.norm(cv2.perspectiveTransform(src[:,None,:],mat)[:,0,:]-dst,axis=1)[keep]
    med=float(np.median(error))
    corners=np.float32([[0,0],[w,0],[w,h],[0,h]])
    shifted=cv2.perspectiveTransform(corners[:,None,:],mat)[:,0,:]
    drift=float(np.max(np.linalg.norm(shifted-corners,axis=1))/math.hypot(w,h))
    hull=cv2.convexHull(dst[keep]);coverage=float(cv2.contourArea(hull)/(w*h))
    if med>a.max_error:raise ValueError(f'Median error {med:.3f}px exceeds {a.max_error}; inspect perspective.')
    if drift>a.max_corner_shift:raise ValueError(f'Corner drift {drift:.3%} too large; fix camera/plate.')
    if coverage<a.min_coverage:raise ValueError(f'Matches cover only {coverage:.1%} of guide; need distributed anchors.')
    aligned=cv2.warpPerspective(gen,mat,(w,h),borderMode=cv2.BORDER_REFLECT)
    Image.fromarray(aligned).save(out,quality=96)
    rec=dict(operation='register_background_only',native_generated_size=native,guide_size=[w,h],output=[w,h],matches=len(good),inliers=nin,median_error_guide_px=med,inlier_hull_coverage=coverage,max_corner_shift_diagonal_fraction=drift,homography_resized_generated_to_guide=mat.tolist(),cad_transformed=False,visual_review_required=True)
    save_record(a.record,rec,a.overwrite);return rec

def validate(a):
    p=Path(a.manifest);d=json.loads(p.read_text(encoding='utf8'));errors=[];notes=[]
    canvas=d.get('canvas',[]);fps=d.get('fps',0)
    if len(canvas)!=2 or any(not isinstance(v,int)or v<=0 for v in canvas):errors.append('canvas must be two positive integers')
    if not isinstance(fps,(int,float))or fps<=0:errors.append('fps must be positive')
    if not d.get('model_revision'):errors.append('model_revision missing')
    if not d.get('camera_record'):errors.append('camera_record missing')
    seen=set()
    for g in d.get('groups',[]):
        if not g.get('source'):errors.append(f"Source missing for {g.get('id')}")
        ids=g.get('element_ids')
        if ids is not None:
            if len(set(ids))!=len(ids):errors.append(f"Duplicate members in {g.get('id')}")
            if 'count'in g and g['count']!=len(ids):errors.append(f"Count/member mismatch in {g.get('id')}")
            for value in ids:
                if value in seen:errors.append(f'Duplicate building membership: {value}')
                seen.add(value)
        else:notes.append(f"Membership not supplied for {g.get('id')}; count is not geometry-verified here.")
    for ar in d.get('areas',[]):
        if not ar.get('source')or not ar.get('area_type'):errors.append(f"Area provenance/type missing: {ar.get('id')}")
        area=ar.get('area_m2');den=ar.get('site_m2');percent=ar.get('percent')
        if not isinstance(area,(int,float))or area<0 or not isinstance(den,(int,float))or den<=0:
            errors.append(f"Invalid area/denominator: {ar.get('id')}");continue
        if not isinstance(percent,(int,float))or abs(percent-area/den*100)>.011:errors.append(f"Percent mismatch: {ar.get('id')}")
    last={}
    for c in d.get('clips',[]):
        ch=c.get('chapter');bounds=c.get('frame_range',[])
        if len(bounds)!=2 or not all(isinstance(x,int)for x in bounds)or bounds[1]<=bounds[0]:errors.append(f"Invalid frame range {c.get('id')}");continue
        if bounds[0]!=last.get(ch,0):errors.append(f"Non-contiguous range in {ch}: {c.get('id')}")
        last[ch]=bounds[1]
        if not c.get('previous_state')or not c.get('active_state'):errors.append(f"State handoff missing: {c.get('id')}")
    if d.get('example_only'):notes.append('EXAMPLE DATA: replace with the new project; successful validation does not authorize reuse of these facts.')
    result=dict(valid=not errors,errors=errors,notes=notes,frames_by_chapter=last)
    if errors:raise ValueError(json.dumps(result,ensure_ascii=False,indent=2))
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    c=sub.add_parser('compose')
    for name in ['background','model','mask','out','record']:c.add_argument('--'+name,required=True)
    c.add_argument('--allow-background-resize',action='store_true');c.add_argument('--grade-night',action='store_true');c.add_argument('--inactive',type=float,default=.62);c.add_argument('--halo',type=float,default=.32);c.add_argument('--overwrite',action='store_true');c.set_defaults(run=compose)
    r=sub.add_parser('register')
    for name in ['guide','generated','exclude','out','record']:r.add_argument('--'+name,required=True)
    r.add_argument('--ratio',type=float,default=.71);r.add_argument('--min-inliers',type=int,default=20);r.add_argument('--max-error',type=float,default=2);r.add_argument('--max-corner-shift',type=float,default=.035);r.add_argument('--min-coverage',type=float,default=.15);r.add_argument('--overwrite',action='store_true');r.set_defaults(run=register)
    v=sub.add_parser('validate');v.add_argument('--manifest',required=True);v.set_defaults(run=validate)
    args=p.parse_args()
    try:print(json.dumps(args.run(args),ensure_ascii=False,indent=2))
    except (ValueError,OSError,ImportError)as e:p.exit(2,str(e)+'\n')

if __name__=='__main__':main()
