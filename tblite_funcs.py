"""مولّد تلقائياً — مكتبة tblite لـ APL.

مكتبة tblite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tblite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TBLITE_FUNCS = {
    "تبليت_اس_TB_ليت": "tblite.ase.TBLite",
    "تبليت_اس_TB_ليت_ريسيت": "tblite.ase.TBLite.reset",
    "تبليت_اس_TB_ليت_ضبط": "tblite.ase.TBLite.set",
    "تبليت_اس_TB_ليت_كالكولات": "tblite.ase.TBLite.calculate",
    "تبليت_تيست_اس_تيست_جفن_1_كستب_0_د": "tblite.test_ase.test_gfn1_xtb_0d",
    "تبليت_تيست_اس_تيست_جفن_1_كستب_3_د": "tblite.test_ase.test_gfn1_xtb_3d",
    "تبليت_تيست_اس_تيست_جفن_2_كستب_0_د": "tblite.test_ase.test_gfn2_xtb_0d",
    "تبليت_تيست_اس_تيست_سبجفن_1_كستب": "tblite.test_ase.test_spgfn1_xtb",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_1_كستب_الب": "tblite.test_ase.test_solvation_gfn1_xtb_alpb",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_1_كستب_جب": "tblite.test_ase.test_solvation_gfn1_xtb_gbe",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_الب": "tblite.test_ase.test_solvation_gfn2_xtb_alpb",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_جب": "tblite.test_ase.test_solvation_gfn2_xtb_gb",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_جبسا": "tblite.test_ase.test_solvation_gfn2_xtb_gbsa",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_دبكم": "tblite.test_ase.test_solvation_gfn2_xtb_ddpcm",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_دكبكم": "tblite.test_ase.test_solvation_gfn2_xtb_ddcpcm",
    "تبليت_تيست_اس_تيست_سولفاتيون_جفن_2_كستب_دكوسمو": "tblite.test_ase.test_solvation_gfn2_xtb_ddcosmo",
    "تبليت_تيست_اس_جلب_كركب_2": "tblite.test_ase.get_crcp2",
    "تبليت_تيست_قكستشيما_تيست_سكف_نوت_كونفيرجيد": "tblite.test_qcschema.test_scf_not_converged",
    "تبليت_تيست_قكستشيما_تيست_قكستشيما": "tblite.test_qcschema.test_qcschema",
    "تبليت_تيست_قكستشيما_تيست_قكستشيما_سولفاتيون": "tblite.test_qcschema.test_qcschema_solvation",
    "تبليت_تيست_قكستشيما_تيست_ونسوبورتيد_باسيس": "tblite.test_qcschema.test_unsupported_basis",
    "تبليت_تيست_قكستشيما_تيست_ونسوبورتيد_دريفير": "tblite.test_qcschema.test_unsupported_driver",
    "تبليت_تيست_قكستشيما_تيست_ونسوبورتيد_كيوردس": "tblite.test_qcschema.test_unsupported_keywords",
    "تبليت_تيست_قكستشيما_تيست_ونسوبورتيد_ميثود": "tblite.test_qcschema.test_unsupported_method",
    "تبليت_تيست_قكستشيما_جلب_اتوميك_ينبوت": "tblite.test_qcschema.get_atomic_input",
    "تبليت_تيست_ليبراري_تيست_فيتور": "tblite.test_library.test_feature",
    "تبليت_تيست_ليبراري_تيست_فيرسيون": "tblite.test_library.test_version",
    "تبليت_تيست_ينتيرفاك_تيست_أرقام": "tblite.test_interface.test_numbers",
    "تبليت_تيست_ينتيرفاك_تيست_بارام_راوندتريب_فيا_بيثون_مابينج": "tblite.test_interface.test_param_roundtrip_via_python_mapping",
    "تبليت_تيست_ينتيرفاك_تيست_بوست_بروسيسينج_ابي": "tblite.test_interface.test_post_processing_api",
    "تبليت_تيست_ينتيرفاك_تيست_تابل_إلى_قاموس_ويثاوت_تومل_ديبيندينسي": "tblite.test_interface.test_table_to_dict_without_toml_dependency",
    "تبليت_تيست_ينتيرفاك_تيست_جفن_1": "tblite.test_interface.test_gfn1",
    "تبليت_تيست_ينتيرفاك_تيست_جفن_1_تسجيل": "tblite.test_interface.test_gfn1_logging",
    "تبليت_تيست_ينتيرفاك_تيست_جفن_2": "tblite.test_interface.test_gfn2",
    "تبليت_تيست_ينتيرفاك_تيست_جفن_2_ميندليس": "tblite.test_interface.test_gfn2_mindless",
    "تبليت_تيست_ينتيرفاك_تيست_سبجفن_1": "tblite.test_interface.test_spgfn1",
    "تبليت_تيست_ينتيرفاك_تيست_سبجفن_1_دينسيتيس": "tblite.test_interface.test_spgfn1_densities",
    "تبليت_تيست_ينتيرفاك_تيست_سبجفن_1_وربيتال_وكوباتيونس": "tblite.test_interface.test_spgfn1_orbital_occupations",
    "تبليت_تيست_ينتيرفاك_تيست_سبجفن_1_وربيتال_وكوباتيونس_اند_كويفيسينتس": "tblite.test_interface.test_spgfn1_orbital_occupations_and_coefficients",
    "تبليت_تيست_ينتيرفاك_تيست_سبجفن_1_وربيتال_ينيرجيس": "tblite.test_interface.test_spgfn1_orbital_energies",
    "تبليت_تيست_ينتيرفاك_تيست_سبين_بولاريزيد_ريستارت": "tblite.test_interface.test_spin_polarized_restart",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_1_الب": "tblite.test_interface.test_solvation_gfn1_alpb",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_1_جب": "tblite.test_interface.test_solvation_gfn1_gbe",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_الب": "tblite.test_interface.test_solvation_gfn2_alpb",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_الب_بار_1_مول": "tblite.test_interface.test_solvation_gfn2_alpb_bar1mol",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_الب_ريفيرينك": "tblite.test_interface.test_solvation_gfn2_alpb_reference",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_جب": "tblite.test_interface.test_solvation_gfn2_gb",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_جبسا": "tblite.test_interface.test_solvation_gfn2_gbsa",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_دبكم": "tblite.test_interface.test_solvation_gfn2_ddpcm",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_دكبكم": "tblite.test_interface.test_solvation_gfn2_ddcpcm",
    "تبليت_تيست_ينتيرفاك_تيست_سولفاتيون_جفن_2_دكوسمو": "tblite.test_interface.test_solvation_gfn2_ddcosmo",
    "تبليت_تيست_ينتيرفاك_تيست_سيمبولس": "tblite.test_interface.test_symbols",
    "تبليت_تيست_ينتيرفاك_تيست_قاموس_إلى_تابل_ريجيكتس_ونسوبورتيد_سيكوينسيس": "tblite.test_interface.test_dict_to_table_rejects_unsupported_sequences",
    "تبليت_تيست_ينتيرفاك_تيست_كالكولاتور_اكسيبتس_بارام_قاموس": "tblite.test_interface.test_calculator_accepts_param_dict",
    "تبليت_تيست_ينتيرفاك_تيست_كستبمل_ابي": "tblite.test_interface.test_xtbml_api",
    "تبليت_تيست_ينتيرفاك_تيست_لوكاليزاتيون_ابي": "tblite.test_interface.test_localization_api",
    "تبليت_تيست_ينتيرفاك_تيست_نتيجة_جيتير": "tblite.test_interface.test_result_getter",
    "تبليت_تيست_ينتيرفاك_تيست_نتيجة_سيتير": "tblite.test_interface.test_result_setter",
    "تبليت_تيست_ينتيرفاك_تيست_نيستيد_بيثون_مابينج_راوندتريب_فيا_تابل_ابي": "tblite.test_interface.test_nested_python_mapping_roundtrip_via_table_api",
    "تبليت_تيست_ينتيرفاك_تيست_ونكنون_اتريبوت": "tblite.test_interface.test_unknown_attribute",
    "تبليت_تيست_ينتيرفاك_تيست_ونكنون_ميثود": "tblite.test_interface.test_unknown_method",
    "تبليت_تيست_ينتيرفاك_تيست_يبي_1": "tblite.test_interface.test_ipea1",
    "تبليت_تيست_ينتيرفاك_تيست_يبي_1_تشارج": "tblite.test_interface.test_ipea1_charge",
    "تبليت_تيست_ينتيرفاك_جلب_الا": "tblite.test_interface.get_ala",
    "تبليت_تيست_ينتيرفاك_جلب_كركب_2": "tblite.test_interface.get_crcp2",
    "تبليت_ليبراري_اري_جلب_حرف": "tblite.library.array_get_char",
    "تبليت_ليبراري_اري_جلب_داوبل": "tblite.library.array_get_double",
    "تبليت_ليبراري_اري_جلب_صحيح_64_ت": "tblite.library.array_get_int64_t",
    "تبليت_ليبراري_اري_جلب_منطقي": "tblite.library.array_get_bool",
    "تبليت_ليبراري_انسخ_نتيجة": "tblite.library.copy_result",
    "تبليت_ليبراري_بوست_بروسيسينج_بوش_باك": "tblite.library.post_processing_push_back",
    "تبليت_ليبراري_بوست_بروسيسينج_بوش_باك_لوكاليزاتيون": "tblite.library.post_processing_push_back_localization",
    "تبليت_ليبراري_تابل_أضف_تابل": "tblite.library.table_add_table",
    "تبليت_ليبراري_تابل_إلى_قاموس": "tblite.library.table_to_dict",
    "تبليت_ليبراري_تابل_جلب_حرف": "tblite.library.table_get_char",
    "تبليت_ليبراري_تابل_جلب_داوبل": "tblite.library.table_get_double",
    "تبليت_ليبراري_تابل_جلب_صحيح_64_ت": "tblite.library.table_get_int64_t",
    "تبليت_ليبراري_تابل_جلب_مفتاح": "tblite.library.table_get_key",
    "تبليت_ليبراري_تابل_جلب_منطقي": "tblite.library.table_get_bool",
    "تبليت_ليبراري_تبليت_كستب_إعداد": "tblite.library.tblite_xtb_config",
    "تبليت_ليبراري_جديد_اري": "tblite.library.new_array",
    "تبليت_ليبراري_جديد_الب_سولفاتيون": "tblite.library.new_alpb_solvation",
    "تبليت_ليبراري_جديد_بارام": "tblite.library.new_param",
    "تبليت_ليبراري_جديد_تابل": "tblite.library.new_table",
    "تبليت_ليبراري_جديد_جب_سولفاتيون": "tblite.library.new_gb_solvation",
    "تبليت_ليبراري_جديد_جب_سولفاتيون_2": "tblite.library.new_gbe_solvation",
    "تبليت_ليبراري_جديد_جبسا_سولفاتيون": "tblite.library.new_gbsa_solvation",
    "تبليت_ليبراري_جديد_جفن_1_كالكولاتور": "tblite.library.new_gfn1_calculator",
    "تبليت_ليبراري_جديد_جفن_2_كالكولاتور": "tblite.library.new_gfn2_calculator",
    "تبليت_ليبراري_جديد_خطأ": "tblite.library.new_error",
    "تبليت_ليبراري_جديد_دكس_سولفاتيون": "tblite.library.new_ddx_solvation",
    "تبليت_ليبراري_جديد_سبين_بولاريزاتيون": "tblite.library.new_spin_polarization",
    "تبليت_ليبراري_جديد_ستروكتور": "tblite.library.new_structure",
    "تبليت_ليبراري_جديد_كستب_كالكولاتور": "tblite.library.new_xtb_calculator",
    "تبليت_ليبراري_جديد_كونتيكست": "tblite.library.new_context",
    "تبليت_ليبراري_جديد_نتيجة": "tblite.library.new_result",
    "تبليت_ليبراري_جديد_يبي_1_كالكولاتور": "tblite.library.new_ipea1_calculator",
    "تبليت_ليبراري_جديد_يليكتريك_فيلد": "tblite.library.new_electric_field",
    "تبليت_ليبراري_جلب_بوست_بروسيسينج_قاموس": "tblite.library.get_post_processing_dict",
    "تبليت_ليبراري_جلب_بوند_ورديرس": "tblite.library.get_bond_orders",
    "تبليت_ليبراري_جلب_تشارجيس": "tblite.library.get_charges",
    "تبليت_ليبراري_جلب_جرادينت": "tblite.library.get_gradient",
    "تبليت_ليبراري_جلب_ديبول": "tblite.library.get_dipole",
    "تبليت_ليبراري_جلب_رقم_من_اتومس": "tblite.library.get_number_of_atoms",
    "تبليت_ليبراري_جلب_رقم_من_سبينس": "tblite.library.get_number_of_spins",
    "تبليت_ليبراري_جلب_رقم_من_وربيتالس": "tblite.library.get_number_of_orbitals",
    "تبليت_ليبراري_جلب_فيتور": "tblite.library.get_feature",
    "تبليت_ليبراري_جلب_فيرسيون": "tblite.library.get_version",
    "تبليت_ليبراري_جلب_فيريال": "tblite.library.get_virial",
    "تبليت_ليبراري_جلب_كالكولاتور_انجولار_مومينتا": "tblite.library.get_calculator_angular_momenta",
    "تبليت_ليبراري_جلب_كالكولاتور_شيل_طبّق": "tblite.library.get_calculator_shell_map",
    "تبليت_ليبراري_جلب_كالكولاتور_وربيتال_طبّق": "tblite.library.get_calculator_orbital_map",
    "تبليت_ليبراري_جلب_كوادروبول": "tblite.library.get_quadrupole",
    "تبليت_ليبراري_جلب_لوكاليزيد_وربيتال_سينتيرس": "tblite.library.get_localized_orbital_centers",
    "تبليت_ليبراري_جلب_وربيتال_وكوباتيونس": "tblite.library.get_orbital_occupations",
    "تبليت_ليبراري_جلب_وربيتال_ينيرجيس": "tblite.library.get_orbital_energies",
    "تبليت_ليبراري_جلب_ينيرجي": "tblite.library.get_energy",
    "تبليت_ليبراري_جلب_ينيرجيس": "tblite.library.get_energies",
    "تبليت_ليبراري_حمّل_وافيفونكتيون": "tblite.library.load_wavefunction",
    "تبليت_ليبراري_خطأ_تشيك": "tblite.library.error_check",
    "تبليت_ليبراري_ساف_وافيفونكتيون": "tblite.library.save_wavefunction",
    "تبليت_ليبراري_ضبط_كالكولاتور_تيمبيراتور_انيلينج": "tblite.library.set_calculator_temperature_annealing",
    "تبليت_ليبراري_ضبط_كالكولاتور_فيربوسيتي": "tblite.library.set_calculator_verbosity",
    "تبليت_ليبراري_ضبط_كالكولاتور_ميكسير": "tblite.library.set_calculator_mixer",
    "تبليت_ليبراري_قاموس_إلى_تابل": "tblite.library.dict_to_table",
    "تبليت_ليبراري_كالكولاتور_بوش_باك": "tblite.library.calculator_push_back",
    "تبليت_ليبراري_كونتيكست_تشيك": "tblite.library.context_check",
    "تبليت_ليبراري_لوجير_رد_نداء": "tblite.library.logger_callback",
    "تبليت_يكسيبتيونس_TB_ليت_رونتيم_خطأ": "tblite.exceptions.TBLiteRuntimeError",
    "تبليت_يكسيبتيونس_TB_ليت_قيمة_خطأ": "tblite.exceptions.TBLiteValueError",
    "تبليت_يكسيبتيونس_TB_ليت_نوع_خطأ": "tblite.exceptions.TBLiteTypeError",
    "تبليت_ينتيرفاك_ستروكتور": "tblite.interface.Structure",
    "تبليت_ينتيرفاك_ستروكتور_حدّث": "tblite.interface.Structure.update",
    "تبليت_ينتيرفاك_سيمبولس_إلى_أرقام": "tblite.interface.symbols_to_numbers",
    "تبليت_ينتيرفاك_كالكولاتور": "tblite.interface.Calculator",
    "تبليت_ينتيرفاك_كالكولاتور_أضف": "tblite.interface.Calculator.add",
    "تبليت_ينتيرفاك_كالكولاتور_جلب": "tblite.interface.Calculator.get",
    "تبليت_ينتيرفاك_كالكولاتور_سينجليبوينت": "tblite.interface.Calculator.singlepoint",
    "تبليت_ينتيرفاك_كالكولاتور_ضبط": "tblite.interface.Calculator.set",
    "تبليت_ينتيرفاك_نتيجة": "tblite.interface.Result",
    "تبليت_ينتيرفاك_نتيجة_جلب": "tblite.interface.Result.get",
    "تبليت_ينتيرفاك_نتيجة_حمّل": "tblite.interface.Result.load",
    "تبليت_ينتيرفاك_نتيجة_ساف": "tblite.interface.Result.save",
    "تبليت_ينتيرفاك_نتيجة_ضبط": "tblite.interface.Result.set",
    "تبليت_ينتيرفاك_نتيجة_قاموس": "tblite.interface.Result.dict",
}

TBLITE_CONSTS = {
    "تبليت_تيست_قكستشيما_TYPE_تشيكينج": "tblite.test_qcschema.TYPE_CHECKING",
    "تبليت_تيست_ينتيرفاك_THR": "tblite.test_interface.THR",
}

IMPORT_MODULES = ['tblite', 'tblite.ase', 'tblite.exceptions', 'tblite.interface', 'tblite.library', 'tblite.test_ase', 'tblite.test_interface', 'tblite.test_library', 'tblite.test_qcschema']
IMPORT_CHECK = r"(?<![\w.])(?:tblite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TBLITE_HELP = [
    "# tblite - مكتبة tblite للغة APL",
]

_TBLITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tblite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TBLITE_CONSTS:
        return TBLITE_CONSTS[word]
    if word in TBLITE_FUNCS:
        return TBLITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TBLITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TBLITE_TOKEN.sub(_tblite_replace, text)
