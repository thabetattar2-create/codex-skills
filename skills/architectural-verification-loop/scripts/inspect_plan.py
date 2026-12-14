#!/usr/bin/env python3
"""Read-only file inventory; does not identify site boundaries or validate geometry."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


def inspect(path):
    path = Path(path)
    result = {'file': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
              'bytes': path.stat().st_size, 'scope': 'technical_inventory_only'}
    ext = path.suffix.lower()
    if ext == '.dxf':
        import ezdxf
        doc = ezdxf.readfile(path)
        layouts = []
        for layout in doc.layouts:
            counts = {}
            texts = []
            inserts = []
            for entity in layout:
                typ = entity.dxftype()
                layer = entity.dxf.get('layer', '0')
                counts.setdefault(layer, Counter())[typ] += 1
                base = {'handle': entity.dxf.get('handle'), 'layer': layer, 'type': typ}
                if typ in ('TEXT', 'MTEXT'):
                    text = entity.plain_text() if typ == 'MTEXT' else entity.dxf.get('text', '')
                    texts.append({**base, 'text': text, 'insert': list(entity.dxf.insert)})
                elif typ == 'INSERT':
                    inserts.append({**base, 'block': entity.dxf.name,
                                    'insert': list(entity.dxf.insert),
                                    'rotation': entity.dxf.get('rotation', 0),
                                    'scale': [entity.dxf.get(k, 1) for k in ('xscale','yscale','zscale')]})
            layouts.append({'name': layout.name,
                            'entities_by_layer': {k: dict(v) for k, v in counts.items()},
                            'top_level_texts': texts, 'top_level_inserts': inserts})
        result.update(type='dxf', version=doc.dxfversion, insunits=doc.header.get('$INSUNITS', 0),
                      layouts=layouts,
                      layers=[{'name': x.dxf.name, 'off': x.is_off(), 'frozen': x.is_frozen()}
                              for x in doc.layers],
                      blocks=[{'name': b.name, 'flags': b.block.dxf.get('flags', 0),
                               'xref_path': b.block.dxf.get('xref_path', '')} for b in doc.blocks],
                      limitations=['INSUNITS is metadata, not a verified physical scale.',
                                   'Nested block contents and attributes are not expanded here.',
                                   'Entity counts are not building counts.',
                                   'No semantic extraction, geometric validation, recovery or modification performed.'])
    elif ext == '.pdf':
        import fitz
        with fitz.open(path) as doc:
            if doc.needs_pass:
                raise ValueError('Encrypted PDF requires an authorized password; no content inspected.')
            pages = []
            for i, page in enumerate(doc):
                pages.append({'page': i + 1, 'rotation': page.rotation,
                              'page_rect_points': list(page.rect),
                              'cropbox_points': list(page.cropbox),
                              'text': page.get_text(),
                              'drawing_path_count': len(page.get_drawings()),
                              'image_reference_count': len(page.get_images(full=True))})
            result.update(type='pdf', pages=pages,
                          limitations=['PDF points are not project units.',
                                       'Text/drawing/image counts do not establish authoritative geometry.',
                                       'Render relevant pages and inspect visually; scanned text may need OCR.'])
    else:
        from PIL import Image
        with Image.open(path) as im:
            result.update(type='raster', format=im.format, pixel_size=list(im.size),
                          mode=im.mode, exif_orientation=im.getexif().get(274),
                          dpi_metadata=im.info.get('dpi'),
                          limitations=['Pixel dimensions and DPI do not establish project scale.',
                                       'No OCR, semantic interpretation, calibration or orientation change performed.'])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    parser.add_argument('--out', help='New JSON output path; never overwrite the input.')
    args = parser.parse_args()
    try:
        if args.out and Path(args.out).resolve() == Path(args.file).resolve():
            raise ValueError('Output must not overwrite the input.')
        report = inspect(args.file)
        payload = json.dumps(report, ensure_ascii=False, indent=2)
        if args.out:
            target = Path(args.out)
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('x', encoding='utf-8') as stream:
                stream.write(payload + '\n')
        else:
            print(payload)
    except Exception as error:
        print(json.dumps({'error': str(error), 'type': type(error).__name__}, ensure_ascii=False))
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
