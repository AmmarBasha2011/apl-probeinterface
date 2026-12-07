"""مولّد تلقائياً — مكتبة probeinterface لـ APL.

مكتبة probeinterface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية probeinterface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROBEINTERFACE_FUNCS = {
    "بروبينتيرفاك_بروب_بروب": "probeinterface.probe.Probe",
    "بروبينتيرفاك_بروب_بروب_أضف_بروب_إلى_زار_جمّع": "probeinterface.probe.Probe.add_probe_to_zarr_group",
    "بروبينتيرفاك_بروب_بروب_إلى_2_د": "probeinterface.probe.Probe.to_2d",
    "بروبينتيرفاك_بروب_بروب_إلى_3_د": "probeinterface.probe.Probe.to_3d",
    "بروبينتيرفاك_بروب_بروب_إلى_داتافرام": "probeinterface.probe.Probe.to_dataframe",
    "بروبينتيرفاك_بروب_بروب_إلى_زار": "probeinterface.probe.Probe.to_zarr",
    "بروبينتيرفاك_بروب_بروب_إلى_قاموس": "probeinterface.probe.Probe.to_dict",
    "بروبينتيرفاك_بروب_بروب_إلى_نومبي": "probeinterface.probe.Probe.to_numpy",
    "بروبينتيرفاك_بروب_بروب_إلى_يماج": "probeinterface.probe.Probe.to_image",
    "بروبينتيرفاك_بروب_بروب_إنشاء_اوتو_شاب": "probeinterface.probe.Probe.create_auto_shape",
    "بروبينتيرفاك_بروب_بروب_انسخ": "probeinterface.probe.Probe.copy",
    "بروبينتيرفاك_بروب_بروب_انوتات": "probeinterface.probe.Probe.annotate",
    "بروبينتيرفاك_بروب_بروب_انوتات_كونتاكتس": "probeinterface.probe.Probe.annotate_contacts",
    "بروبينتيرفاك_بروب_بروب_تشيك_انوتاتيونس": "probeinterface.probe.Probe.check_annotations",
    "بروبينتيرفاك_بروب_بروب_جلب_تيتل": "probeinterface.probe.Probe.get_title",
    "بروبينتيرفاك_بروب_بروب_جلب_شانك_عدد": "probeinterface.probe.Probe.get_shank_count",
    "بروبينتيرفاك_بروب_بروب_جلب_شانكس": "probeinterface.probe.Probe.get_shanks",
    "بروبينتيرفاك_بروب_بروب_جلب_شريحة": "probeinterface.probe.Probe.get_slice",
    "بروبينتيرفاك_بروب_بروب_جلب_كونتاكت_عدد": "probeinterface.probe.Probe.get_contact_count",
    "بروبينتيرفاك_بروب_بروب_جلب_كونتاكت_فيرتيسيس": "probeinterface.probe.Probe.get_contact_vertices",
    "بروبينتيرفاك_بروب_بروب_دوّر": "probeinterface.probe.Probe.rotate",
    "بروبينتيرفاك_بروب_بروب_دوّر_كونتاكتس": "probeinterface.probe.Probe.rotate_contacts",
    "بروبينتيرفاك_بروب_بروب_ضبط_بلانار_كونتاور": "probeinterface.probe.Probe.set_planar_contour",
    "بروبينتيرفاك_بروب_بروب_ضبط_ديفيك_تشانيل_ينديسيس": "probeinterface.probe.Probe.set_device_channel_indices",
    "بروبينتيرفاك_بروب_بروب_ضبط_شانك_يدس": "probeinterface.probe.Probe.set_shank_ids",
    "بروبينتيرفاك_بروب_بروب_ضبط_كونتاكت_يدس": "probeinterface.probe.Probe.set_contact_ids",
    "بروبينتيرفاك_بروب_بروب_ضبط_كونتاكتس": "probeinterface.probe.Probe.set_contacts",
    "بروبينتيرفاك_بروب_بروب_فروم_داتافرام": "probeinterface.probe.Probe.from_dataframe",
    "بروبينتيرفاك_بروب_بروب_فروم_زار": "probeinterface.probe.Probe.from_zarr",
    "بروبينتيرفاك_بروب_بروب_فروم_زار_جمّع": "probeinterface.probe.Probe.from_zarr_group",
    "بروبينتيرفاك_بروب_بروب_فروم_قاموس": "probeinterface.probe.Probe.from_dict",
    "بروبينتيرفاك_بروب_بروب_فروم_نومبي": "probeinterface.probe.Probe.from_numpy",
    "بروبينتيرفاك_بروب_بروب_موف": "probeinterface.probe.Probe.move",
    "بروبينتيرفاك_بروب_بروب_ويرينج_إلى_ديفيك": "probeinterface.probe.Probe.wiring_to_device",
    "بروبينتيرفاك_بروب_سيليكت_اكسيس": "probeinterface.probe.select_axes",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع": "probeinterface.probegroup.ProbeGroup",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_أضف_بروب": "probeinterface.probegroup.ProbeGroup.add_probe",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_إلى_داتافرام": "probeinterface.probegroup.ProbeGroup.to_dataframe",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_إلى_قاموس": "probeinterface.probegroup.ProbeGroup.to_dict",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_إلى_نومبي": "probeinterface.probegroup.ProbeGroup.to_numpy",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_انسخ": "probeinterface.probegroup.ProbeGroup.copy",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_اوتو_جينيرات_كونتاكت_يدس": "probeinterface.probegroup.ProbeGroup.auto_generate_contact_ids",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_جلب_جلوبال_ديفيك_تشانيل_ينديسيس": "probeinterface.probegroup.ProbeGroup.get_global_device_channel_indices",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_جلب_جلوبال_كونتاكت_بوسيتيونس": "probeinterface.probegroup.ProbeGroup.get_global_contact_positions",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_جلب_جلوبال_كونتاكت_يدس": "probeinterface.probegroup.ProbeGroup.get_global_contact_ids",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_جلب_شريحة": "probeinterface.probegroup.ProbeGroup.get_slice",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_جلب_كونتاكت_عدد": "probeinterface.probegroup.ProbeGroup.get_contact_count",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_سيليكت_بروبيس": "probeinterface.probegroup.ProbeGroup.select_probes",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_سيليكت_كونتاكتس": "probeinterface.probegroup.ProbeGroup.select_contacts",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_ضبط_جلوبال_ديفيك_تشانيل_ينديسيس": "probeinterface.probegroup.ProbeGroup.set_global_device_channel_indices",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_فروم_قاموس": "probeinterface.probegroup.ProbeGroup.from_dict",
    "بروبينتيرفاك_بروبيجراوب_بروب_جمّع_فروم_نومبي": "probeinterface.probegroup.ProbeGroup.from_numpy",
    "بروبينتيرفاك_بلوتينج_إنشاء_بروب_بوليجونس": "probeinterface.plotting.create_probe_polygons",
    "بروبينتيرفاك_بلوتينج_بلوت_بروب": "probeinterface.plotting.plot_probe",
    "بروبينتيرفاك_بلوتينج_بلوت_بروبيجراوب": "probeinterface.plotting.plot_probegroup",
    "بروبينتيرفاك_بلوتينج_عند_ريليس": "probeinterface.plotting.on_release",
    "بروبينتيرفاك_جينيراتور_جينيرات_تيترود": "probeinterface.generator.generate_tetrode",
    "بروبينتيرفاك_جينيراتور_جينيرات_دومي_بروب": "probeinterface.generator.generate_dummy_probe",
    "بروبينتيرفاك_جينيراتور_جينيرات_دومي_بروب_جمّع": "probeinterface.generator.generate_dummy_probe_group",
    "بروبينتيرفاك_جينيراتور_جينيرات_لينير_بروب": "probeinterface.generator.generate_linear_probe",
    "بروبينتيرفاك_جينيراتور_جينيرات_مولتي_شانك": "probeinterface.generator.generate_multi_shank",
    "بروبينتيرفاك_جينيراتور_جينيرات_مولتي_كولومنس_بروب": "probeinterface.generator.generate_multi_columns_probe",
    "بروبينتيرفاك_شانك_شانك": "probeinterface.shank.Shank",
    "بروبينتيرفاك_شانك_شانك_جلب_كونتاكت_عدد": "probeinterface.shank.Shank.get_contact_count",
    "بروبينتيرفاك_شانك_شانك_جلب_ينديسيس": "probeinterface.shank.Shank.get_indices",
    "بروبينتيرفاك_ليبراري_امسح_ذاكرة_مؤقتة": "probeinterface.library.clear_cache",
    "بروبينتيرفاك_ليبراري_جلب_بروب": "probeinterface.library.get_probe",
    "بروبينتيرفاك_ليبراري_جلب_تاجس_ين_ليبراري": "probeinterface.library.get_tags_in_library",
    "بروبينتيرفاك_ليبراري_جلب_ذاكرة_مؤقتة_فولدير": "probeinterface.library.get_cache_folder",
    "بروبينتيرفاك_ليبراري_جلب_فروم_ذاكرة_مؤقتة": "probeinterface.library.get_from_cache",
    "بروبينتيرفاك_ليبراري_جلب_كل_تاجس": "probeinterface.library.get_all_tags",
    "بروبينتيرفاك_ليبراري_دونلود_بروبينتيرفاك_ملف": "probeinterface.library.download_probeinterface_file",
    "بروبينتيرفاك_ليبراري_ذاكرة_مؤقتة_فول_ليبراري": "probeinterface.library.cache_full_library",
    "بروبينتيرفاك_ليبراري_قائمة_بروبيس_حسب_مانوفاكتورير": "probeinterface.library.list_probes_by_manufacturer",
    "بروبينتيرفاك_ليبراري_قائمة_جيثوب_فولديرس": "probeinterface.library.list_github_folders",
    "بروبينتيرفاك_ليبراري_قائمة_كل_بروبيس": "probeinterface.library.list_all_probes",
    "بروبينتيرفاك_ليبراري_قائمة_مانوفاكتوريرس": "probeinterface.library.list_manufacturers",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_سبيكيجادجيتس": "probeinterface.neuropixels_tools.read_spikegadgets",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_سبيكيجادجيتس_نيوروبيكسيلس": "probeinterface.neuropixels_tools.read_spikegadgets_neuropixels",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_سبيكيجلكس": "probeinterface.neuropixels_tools.read_spikeglx",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_وبينيفيس": "probeinterface.neuropixels_tools.read_openephys",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_وبينيفيس_نيوروبيكسيلس": "probeinterface.neuropixels_tools.read_openephys_neuropixels",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اقرأ_يمرو": "probeinterface.neuropixels_tools.read_imro",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_اكتب_يمرو": "probeinterface.neuropixels_tools.write_imro",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_بارس_سبيكيجادجيتس_هيدير": "probeinterface.neuropixels_tools.parse_spikegadgets_header",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_بارس_سبيكيجلكس_سنس_جيوم_طبّق": "probeinterface.neuropixels_tools.parse_spikeglx_snsGeomMap",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_بارس_سبيكيجلكس_ميتا": "probeinterface.neuropixels_tools.parse_spikeglx_meta",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_بويلد_نيوروبيكسيلس_بروب": "probeinterface.neuropixels_tools.build_neuropixels_probe",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_جلب_سافيد_تشانيل_ينديسيس_فروم_سبيكيجلكس_ميتا": "probeinterface.neuropixels_tools.get_saved_channel_indices_from_spikeglx_meta",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_جلب_سافيد_تشانيل_ينديسيس_فروم_وبينيفيس_سيتينجس": "probeinterface.neuropixels_tools.get_saved_channel_indices_from_openephys_settings",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_يملك_سبيكيجادجيتس_نيوروبيكسيلس_بروبيس": "probeinterface.neuropixels_tools.has_spikegadgets_neuropixels_probes",
    "بروبينتيرفاك_نيوروبيكسيلس_تولس_يملك_نيوروبيكسيلس_بروبيس": "probeinterface.neuropixels_tools.has_neuropixels_probes",
    "بروبينتيرفاك_وتيلس_جلب_اوتو_ليمس": "probeinterface.utils.get_auto_lims",
    "بروبينتيرفاك_وتيلس_جينيرات_فريد_يدس": "probeinterface.utils.generate_unique_ids",
    "بروبينتيرفاك_وتيلس_كومبين_بروبيس": "probeinterface.utils.combine_probes",
    "بروبينتيرفاك_وتيلس_يمبورت_سافيلي": "probeinterface.utils.import_safely",
    "بروبينتيرفاك_ويرينج_جلب_افيلابل_باثويس": "probeinterface.wiring.get_available_pathways",
    "بروبينتيرفاك_ويرينج_جلب_باثوي": "probeinterface.wiring.get_pathway",
    "بروبينتيرفاك_ويرينج_وير_بروب": "probeinterface.wiring.wire_probe",
    "بروبينتيرفاك_يو_اقرأ_3_برين": "probeinterface.io.read_3brain",
    "بروبينتيرفاك_يو_اقرأ_BIDS_بروب": "probeinterface.io.read_BIDS_probe",
    "بروبينتيرفاك_يو_اقرأ_برب": "probeinterface.io.read_prb",
    "بروبينتيرفاك_يو_اقرأ_بروبينتيرفاك": "probeinterface.io.read_probeinterface",
    "بروبينتيرفاك_يو_اقرأ_كسف": "probeinterface.io.read_csv",
    "بروبينتيرفاك_يو_اقرأ_ماكسويل": "probeinterface.io.read_maxwell",
    "بروبينتيرفاك_يو_اقرأ_ميريك": "probeinterface.io.read_mearec",
    "بروبينتيرفاك_يو_اقرأ_نوب": "probeinterface.io.read_nwb",
    "بروبينتيرفاك_يو_اكتب_BIDS_بروب": "probeinterface.io.write_BIDS_probe",
    "بروبينتيرفاك_يو_اكتب_برب": "probeinterface.io.write_prb",
    "بروبينتيرفاك_يو_اكتب_بروبينتيرفاك": "probeinterface.io.write_probeinterface",
    "بروبينتيرفاك_يو_اكتب_كسف": "probeinterface.io.write_csv",
}

PROBEINTERFACE_CONSTS = {
}

IMPORT_MODULES = ['probeinterface', 'probeinterface.generator', 'probeinterface.io', 'probeinterface.library', 'probeinterface.neuropixels_tools', 'probeinterface.plotting', 'probeinterface.probe', 'probeinterface.probegroup', 'probeinterface.shank', 'probeinterface.utils', 'probeinterface.wiring']
IMPORT_CHECK = r"(?<![\w.])(?:probeinterface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROBEINTERFACE_HELP = [
    "# probeinterface - مكتبة probeinterface للغة APL",
]

_PROBEINTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _probeinterface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROBEINTERFACE_CONSTS:
        return PROBEINTERFACE_CONSTS[word]
    if word in PROBEINTERFACE_FUNCS:
        return PROBEINTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROBEINTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROBEINTERFACE_TOKEN.sub(_probeinterface_replace, text)
