"""Refresh the included Dutch instructions and rule out any code changes."""
from pathlib import Path
from zipfile import ZipFile
for path in Path('files').glob('*.zip'):
    new=path.with_suffix('.tmp')
    with ZipFile(path) as old,ZipFile(new,'w',compresslevel=9) as out:
        for entry in old.infolist():
            name=entry.filename
            value=old.read(name)
            if name.startswith('webshade-mail/docs/') and name.endswith('.md') and not Path(name).name.startswith(('RELEASE-NOTES-','TESTSTATUS-')):
                value=value.replace(b'0.6.77',b'0.6.78')
                if name.endswith('/RELEASES.md'):
                    value=value.replace(b'`6080`',b'`6081`')
                if name.endswith('/WINDOWS-TESTEN.md'):
                    value=value.replace(b'iedere vijf minuten',b'iedere 15 minuten')
            out.writestr(entry,value)
    with ZipFile(new) as current, ZipFile(path) as old:
        assert current.testzip() is None
        assert old.namelist()==current.namelist()
        for name in current.namelist():
            if current.read(name)!=old.read(name):
                assert name.startswith('webshade-mail/docs/') and name.endswith('.md')
    new.replace(path)
