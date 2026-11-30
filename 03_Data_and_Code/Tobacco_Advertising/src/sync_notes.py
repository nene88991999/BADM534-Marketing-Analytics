"""Refresh exact Python blocks and generated TikZ in the course notes."""
from pathlib import Path
from common import HERE


def main():
    root = HERE.parents[1]
    notes = root/'06_Lecture_Notes/cases/Tobacco_Advertising.md'
    text = notes.read_text()
    names = ['common', 'rebuild_selection', 'prepare_data', 'analyze_markets', 'analyze_media',
             'analyze_ads', 'analyze_health', 'decision_examples', 'run', 'verify']
    titles = ['Paths and Output', 'Systematic Image Selection', 'Source Tables and Image Records', 'Trading-Area Regression and Prediction',
              'Media Joins and Segmentation', 'Image Codes and Text Clusters', 'Lung-Cancer Mortality',
              'Synthetic Decisions and Experiments', 'Complete Offline Run', 'Independent Checks']
    blocks = []
    for name, title in zip(names, titles):
        relative = '../../03_Data_and_Code/Tobacco_Advertising/src/'+name+'.py'
        blocks.append('### '+title+'\n\nPython source: ['+name+'.py]('+relative+')\n\n```python\n'+
                      (HERE/'src'/f'{name}.py').read_text().rstrip()+'\n```')
    start, end = '<!-- PYTHON_PIPELINE_START -->', '<!-- PYTHON_PIPELINE_END -->'
    before, rest = text.split(start); _, after = rest.split(end)
    notes.write_text(before+start+'\n\n'+'\n\n'.join(blocks)+'\n\n'+end+after)
    for source in (HERE/'results/figures').glob('M09_tobacco_*.tex'):
        (root/'06_Lecture_Notes/figures'/source.name).write_bytes(source.read_bytes())
    print('Synchronized', len(names), 'Python blocks and generated TikZ.')


if __name__ == '__main__':
    main()
