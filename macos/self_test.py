"""Small runtime check for the installed app and its bundled OpenCC data."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from docx import Document

from doc_converter import convert_docx_file
from mac_opencc import OpenCC


def run_self_test():
    cases = {
        't2gov': ('啟淨垔', '啓净垔'),
        't2s': ('繁體中文', '繁体中文'),
        's2t': ('简体中文', '簡體中文'),
        't2gov_jieba': ('啟淨', '啓净'),
        't2gov_jieba_traditional': ('啟淨', '啓净'),
    }
    for mode, (source, expected) in cases.items():
        actual = OpenCC(mode).convert(source)
        if actual != expected:
            raise AssertionError(f'{mode}: {source!r} -> {actual!r}; expected {expected!r}')
        print(f'{mode}: {actual}')
    regressions = [
        ("t2gov", "㢮㯐㹅揔摠辝𥿉偁尢", "弛橢總總總辭襪偁尢"),
        ("t2gov_keep_simp", "㢮㯐㹅揔摠辝𥿉偁尢鼍", "弛橢總總總辭襪偁尢鼍"),
        ("t2s", "㢮偁尢薹闫", "弛偁尢薹闫"),
        ("v2s", "㢮偁尢闫", "弛偁尢闫"),
        ("s2t", "不准动 不准走 好困惑 好困难 干聊 扎着 卡里",
         "不准動 不准走 好困惑 好困難 乾聊 扎着 卡里"),
        ("t2gov", "不准動 不准走 好困惑 好困難 紮着 卡裏",
         "不准動 不准走 好困惑 好困難 扎着 卡裏"),
    ]
    for mode, source, expected in regressions:
        actual = OpenCC(mode).convert(source)
        assert actual == expected, (mode, source, actual, expected)
    print(f"1.5.1 dictionary regressions: {len(regressions)} cases OK")
    print('OpenCC resources: OK')

    with TemporaryDirectory() as directory:
        source = Path(directory) / 'sample.docx'
        document = Document()
        document.add_paragraph('啟淨')
        document.save(source)
        result = convert_docx_file(str(source), directory, 't2gov', log_callback=print)
        assert result, 'DOCX conversion failed'
        converted = Document(result)
        assert converted.paragraphs[0].text == '啓净'
        with ZipFile(result) as package:
            regions = [name for name in package.namelist()
                       if name.startswith(('word/header', 'word/footer'))]
            assert not regions, regions
    print('DOCX header/footer resources: OK')


if __name__ == '__main__':
    run_self_test()
