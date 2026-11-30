"""Keep complete Python blocks and generated TikZ aligned with the notes."""
from common import HERE


def main():
    root = HERE.parents[1]
    notes = root/'06_Lecture_Notes/cases/Grubhub.md'
    text = notes.read_text()
    names = ['common', 'observed', 'evidence', 'simulations', 'figures', 'verify', 'run']
    titles = ['Paths and Currency', 'Observed Fees and Bags', 'Text Retrieval and Codes',
              'Synthetic Experiments and Decisions', 'Editable Figures', 'Independent Checks', 'Complete Run']
    blocks = []
    for name, title in zip(names, titles):
        relative = '../../03_Data_and_Code/Grubhub/src/'+name+'.py'
        blocks.append('### '+title+'\n\nPython source: ['+name+'.py]('+relative+')\n\n```python\n'+
            (HERE/'src'/f'{name}.py').read_text().rstrip()+'\n```')
    start, end = '<!-- PYTHON_PIPELINE_START -->', '<!-- PYTHON_PIPELINE_END -->'
    before, rest = text.split(start); _, after = rest.split(end)
    notes.write_text(before+start+'\n\n'+'\n\n'.join(blocks)+'\n\n'+end+after)
    for source in (HERE/'results/figures').glob('*.tex'):
        (root/'06_Lecture_Notes/figures'/source.name).write_bytes(source.read_bytes())
    print('Synchronized seven complete programs and eight TikZ figures.')


if __name__ == '__main__':
    main()
