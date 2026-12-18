"""مولّد تلقائياً — مكتبة audinterface لـ APL.

مكتبة audinterface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية audinterface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDINTERFACE_FUNCS = {
    "أود_إنترفيس_كور_بروسيس_بروسيس": "audinterface.core.process.Process",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_سيجنال": "audinterface.core.process.Process.process_signal",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_سيجنال_فروم_فهرس": "audinterface.core.process.Process.process_signal_from_index",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_فهرس": "audinterface.core.process.Process.process_index",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_فولدير": "audinterface.core.process.Process.process_folder",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_فيليس": "audinterface.core.process.Process.process_files",
    "أود_إنترفيس_كور_بروسيس_بروسيس_بروسيس_ملف": "audinterface.core.process.Process.process_file",
    "أود_إنترفيس_كور_بروسيس_ويث_كونتيكست_بروسيس_ويث_كونتيكست": "audinterface.core.process_with_context.ProcessWithContext",
    "أود_إنترفيس_كور_بروسيس_ويث_كونتيكست_بروسيس_ويث_كونتيكست_بروسيس_سيجنال_فروم_فهرس": "audinterface.core.process_with_context.ProcessWithContext.process_signal_from_index",
    "أود_إنترفيس_كور_بروسيس_ويث_كونتيكست_بروسيس_ويث_كونتيكست_بروسيس_فهرس": "audinterface.core.process_with_context.ProcessWithContext.process_index",
    "أود_إنترفيس_كور_بروسيس_ويث_كونتيكست_يدينتيتي": "audinterface.core.process_with_context.identity",
    "أود_إنترفيس_كور_بروسيس_يدينتيتي": "audinterface.core.process.identity",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت": "audinterface.core.segment.Segment",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_تابل": "audinterface.core.segment.Segment.process_table",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_سيجنال": "audinterface.core.segment.Segment.process_signal",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_سيجنال_فروم_فهرس": "audinterface.core.segment.Segment.process_signal_from_index",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_فهرس": "audinterface.core.segment.Segment.process_index",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_فولدير": "audinterface.core.segment.Segment.process_folder",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_فيليس": "audinterface.core.segment.Segment.process_files",
    "أود_إنترفيس_كور_سيجمينت_سيجمينت_بروسيس_ملف": "audinterface.core.segment.Segment.process_file",
    "أود_إنترفيس_كور_سيجمينت_سيجنال_فهرس": "audinterface.core.segment.signal_index",
    "أود_إنترفيس_كور_سيجمينت_ميرج_فهرس": "audinterface.core.segment.merge_index",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور": "audinterface.core.segment_with_feature.SegmentWithFeature",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_تابل": "audinterface.core.segment_with_feature.SegmentWithFeature.process_table",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_سيجنال": "audinterface.core.segment_with_feature.SegmentWithFeature.process_signal",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_سيجنال_فروم_فهرس": "audinterface.core.segment_with_feature.SegmentWithFeature.process_signal_from_index",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_فهرس": "audinterface.core.segment_with_feature.SegmentWithFeature.process_index",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_فولدير": "audinterface.core.segment_with_feature.SegmentWithFeature.process_folder",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_فيليس": "audinterface.core.segment_with_feature.SegmentWithFeature.process_files",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_سيجمينت_ويث_فيتور_بروسيس_ملف": "audinterface.core.segment_with_feature.SegmentWithFeature.process_file",
    "أود_إنترفيس_كور_سيجمينت_ويث_فيتور_يمبتي_سيريس": "audinterface.core.segment_with_feature.empty_series",
    "أود_إنترفيس_كور_سيجمينت_ينفيرت_فهرس": "audinterface.core.segment.invert_index",
    "أود_إنترفيس_كور_سيجمينت_ينفيرتيد_بروسيس_فونك": "audinterface.core.segment.inverted_process_func",
    "أود_إنترفيس_كور_فيتور_زيروس": "audinterface.core.feature.zeros",
    "أود_إنترفيس_كور_فيتور_فيتور": "audinterface.core.feature.Feature",
    "أود_إنترفيس_كور_فيتور_فيتور_إلى_نومبي": "audinterface.core.feature.Feature.to_numpy",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_سيجنال": "audinterface.core.feature.Feature.process_signal",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_سيجنال_فروم_فهرس": "audinterface.core.feature.Feature.process_signal_from_index",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_فهرس": "audinterface.core.feature.Feature.process_index",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_فولدير": "audinterface.core.feature.Feature.process_folder",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_فيليس": "audinterface.core.feature.Feature.process_files",
    "أود_إنترفيس_كور_فيتور_فيتور_بروسيس_ملف": "audinterface.core.feature.Feature.process_file",
    "أود_إنترفيس_كور_وتيلس_إلى_اري": "audinterface.core.utils.to_array",
    "أود_إنترفيس_كور_وتيلس_إلى_فرق_زمني": "audinterface.core.utils.to_timedelta",
    "أود_إنترفيس_كور_وتيلس_اسيرت_فهرس": "audinterface.core.utils.assert_index",
    "أود_إنترفيس_كور_وتيلس_اقرأ_اوديو": "audinterface.core.utils.read_audio",
    "أود_إنترفيس_كور_وتيلس_بريبروسيس_سيجنال": "audinterface.core.utils.preprocess_signal",
    "أود_إنترفيس_كور_وتيلس_سيجمينت_إلى_ينديسيس": "audinterface.core.utils.segment_to_indices",
    "أود_إنترفيس_كور_وتيلس_سيجمينتس_إلى_ينديسيس": "audinterface.core.utils.segments_to_indices",
    "أود_إنترفيس_كور_وتيلس_سيجنال_فهرس": "audinterface.core.utils.signal_index",
    "أود_إنترفيس_كور_وتيلس_منزلق_نافذة": "audinterface.core.utils.sliding_window",
    "أود_إنترفيس_كور_وتيلس_هل_سكالار": "audinterface.core.utils.is_scalar",
}

AUDINTERFACE_CONSTS = {
}

IMPORT_MODULES = ['audinterface', 'audinterface.core.feature', 'audinterface.core.process', 'audinterface.core.process_with_context', 'audinterface.core.segment', 'audinterface.core.segment_with_feature', 'audinterface.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:audinterface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDINTERFACE_HELP = [
    "# audinterface - مكتبة audinterface للغة APL",
]

_AUDINTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _audinterface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDINTERFACE_CONSTS:
        return AUDINTERFACE_CONSTS[word]
    if word in AUDINTERFACE_FUNCS:
        return AUDINTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDINTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDINTERFACE_TOKEN.sub(_audinterface_replace, text)
