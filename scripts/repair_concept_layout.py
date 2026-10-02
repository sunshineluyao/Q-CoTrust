"""Repair protected label bands in frozen editable concept masters."""
from pathlib import Path
import argparse
import shutil
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = '{http://www.w3.org/2000/svg}'
ET.register_namespace('', NS[1:-1])


def repair(name, target):
    source = ROOT / 'artifacts/camera_ready_layout/input_vectors' / (name+'.svg')
    tree = ET.parse(source)
    root = tree.getroot()
    # Keep renderer queries and declared container geometry in the same units.
    _, _, width, height = map(float, root.get('viewBox').split())
    root.set('width',f'{width:g}px'); root.set('height',f'{height:g}px')
    for element in root.iter():
        eid = element.get('id', '')
        text = ''.join(element.itertext()) if element.tag == NS+'text' else ''
        if name == 'fig_general_framework_v7':
            if text == 'shared event':
                element.set('x','113'); element.set('y','104'); element.set('text-anchor','start')
            if eid.endswith('objective-circuit-225-90'):
                element.set('transform','translate(225 105) scale(0.55)')
            if text == 'ideal correlation · pair-free':
                element.set('x','202');element.set('y','200')
            if eid.endswith('quantum-network-stock-248-222'):
                element.set('transform','translate(248 255) scale(0.45)')
            if eid.endswith('-013') or eid.endswith('-014'): element.set('y','242.4')
            if eid.endswith('-018'): element.set('y','347')
            if eid.endswith('-012') or eid.endswith('-014'): element.set('x','235')
            if eid.endswith('-016'):element.set('x','396')
            if element.tag == NS+'circle':
                cx,cy = float(element.get('cx','0')),float(element.get('cy','0'))
                if cx in (212,372) and float(element.get('r','0'))>9:
                    element.set('r','16')
                    if cx==212 and cy>150: element.set('cy','238')
                if cx in (99,298,515) and cy>350: element.set('r','12')
            if element.tag == NS+'line' and element.get('y1')=='352':
                element.set('y1','354'); element.set('y2','354')
            if eid.endswith('-027'):element.set('x','118')
            if eid.endswith('-029'):element.set('x','317')
            if eid.endswith('-031'):element.set('x','534')
            if element.tag == NS+'line' and element.get('y1')=='348':
                element.set('y1','354');element.set('y2','354')
            if element.tag == NS+'path' and element.get('d')=='M130 281C191 291 274 273 365 201':
                element.set('d','M130 281C191 291 300 291 354 272L365 250L365 201')
            if element.tag == NS+'path' and element.get('d')=='M130 268C168 242 205 244 248 251':
                element.set('d','M130 268C168 252 205 260 248 277')
        if name == 'fig_evidence_open_questions_v7':
            if eid.endswith('-005'):
                element.set('x','24');element.set('y','278');element.set('text-anchor','start')
                element.attrib.pop('transform',None)
            offsets={'-008':'220','-009':'236','-010':'182','-011':'198','-012':'146','-013':'162'}
            for ending, y in offsets.items():
                if eid.endswith(ending):element.set('y',y)
            if eid.endswith('-008') or eid.endswith('-009'):element.set('x','133')
            if eid.endswith('-010') or eid.endswith('-011'):element.set('x','244')
            if eid.endswith('-012'):element.set('x','383')
            if eid.endswith('-013'):
                element.text=''
                ET.SubElement(element,NS+'tspan',{'x':'376','y':'162'}).text='visibility · price'
                ET.SubElement(element,NS+'tspan',{'x':'376','y':'178'}).text='reliability'
        if name == 'fig_literature_positioning_v7' and eid.endswith('-021'):
            element.set('x','625');element.set('y','186')
    svg = target / (name+'.svg')
    if name == 'fig_general_framework_v7':
        containers = {(212.0, 106.0): 'role-A-container', (212.0, 238.0): 'role-I-container', (372.0, 112.0): 'role-T-container'}
        for element in root.iter():
            if element.tag == NS+'circle':
                key = (float(element.get('cx','0')), float(element.get('cy','0')))
                if key in containers: element.set('id', containers[key])
            if element.tag == NS+'text' and element.get('id','').endswith(('-011','-013','-015')):
                role = {'-011':'A','-013':'I','-015':'T'}[element.get('id')[-4:]]
                element.attrib.pop('data-containment',None)
                element.set('data-container','role-'+role+'-container')
                element.set('data-padding','2')
        for parent in root.iter():
            for child in list(parent):
                if child.tag == NS+'circle' and child.get('cx') in ('99','298','515') and float(child.get('cy','0'))>350:
                    parent.remove(child)
    tree.write(svg,encoding='unicode',xml_declaration=True)
    subprocess.run(['inkscape',str(svg),'--export-type=pdf','--export-filename='+str(svg.with_suffix('.pdf'))],check=True,capture_output=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--paper',type=Path,required=True)
    args=parser.parse_args()
    target=ROOT/'figures_camera_ready';target.mkdir(exist_ok=True)
    for name in ['fig_general_framework_v7','fig_evidence_open_questions_v7','fig_literature_positioning_v7']:
        repair(name,target)
        for suffix in ['.svg','.pdf']:
            shutil.copy2(target/(name+suffix),args.paper/'figs'/(name+suffix))


if __name__=='__main__':main()
