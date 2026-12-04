"""مولّد تلقائياً — مكتبة substrait لـ APL.

مكتبة substrait للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية substrait، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUBSTRAIT_FUNCS = {
    "سوبستريت_الجيبرا_ب_2_اجريجات_ريل": "substrait.algebra_pb2.AggregateRel",
    "سوبستريت_الجيبرا_ب_2_اجريجات_فونكتيون": "substrait.algebra_pb2.AggregateFunction",
    "سوبستريت_الجيبرا_ب_2_اربط_ريل": "substrait.algebra_pb2.JoinRel",
    "سوبستريت_الجيبرا_ب_2_اقرأ_ريل": "substrait.algebra_pb2.ReadRel",
    "سوبستريت_الجيبرا_ب_2_اكتب_ريل": "substrait.algebra_pb2.WriteRel",
    "سوبستريت_الجيبرا_ب_2_بروجيكت_ريل": "substrait.algebra_pb2.ProjectRel",
    "سوبستريت_الجيبرا_ب_2_توب_N_ريل": "substrait.algebra_pb2.TopNRel",
    "سوبستريت_الجيبرا_ب_2_حدّث_ريل": "substrait.algebra_pb2.UpdateRel",
    "سوبستريت_الجيبرا_ب_2_دل_ريل": "substrait.algebra_pb2.DdlRel",
    "سوبستريت_الجيبرا_ب_2_ديناميك_باراميتير": "substrait.algebra_pb2.DynamicParameter",
    "سوبستريت_الجيبرا_ب_2_رتّب_ريل": "substrait.algebra_pb2.SortRel",
    "سوبستريت_الجيبرا_ب_2_رتّب_فيلد": "substrait.algebra_pb2.SortField",
    "سوبستريت_الجيبرا_ب_2_ريفيرينك_ريل": "substrait.algebra_pb2.ReferenceRel",
    "سوبستريت_الجيبرا_ب_2_ريل": "substrait.algebra_pb2.Rel",
    "سوبستريت_الجيبرا_ب_2_ريل_روت": "substrait.algebra_pb2.RelRoot",
    "سوبستريت_الجيبرا_ب_2_ريل_كومون": "substrait.algebra_pb2.RelCommon",
    "سوبستريت_الجيبرا_ب_2_صفّي_ريل": "substrait.algebra_pb2.FilterRel",
    "سوبستريت_الجيبرا_ب_2_ضبط_ريل": "substrait.algebra_pb2.SetRel",
    "سوبستريت_الجيبرا_ب_2_فونكتيون_ارجومينت": "substrait.algebra_pb2.FunctionArgument",
    "سوبستريت_الجيبرا_ب_2_فونكتيون_خيار": "substrait.algebra_pb2.FunctionOption",
    "سوبستريت_الجيبرا_ب_2_فيتش_ريل": "substrait.algebra_pb2.FetchRel",
    "سوبستريت_الجيبرا_ب_2_كروس_ريل": "substrait.algebra_pb2.CrossRel",
    "سوبستريت_الجيبرا_ب_2_كومباريسون_اربط_مفتاح": "substrait.algebra_pb2.ComparisonJoinKey",
    "سوبستريت_الجيبرا_ب_2_كونسيستينت_قسّم_نافذة_ريل": "substrait.algebra_pb2.ConsistentPartitionWindowRel",
    "سوبستريت_الجيبرا_ب_2_لاتيرال_اربط_ريل": "substrait.algebra_pb2.LateralJoinRel",
    "سوبستريت_الجيبرا_ب_2_ميرج_اربط_ريل": "substrait.algebra_pb2.MergeJoinRel",
    "سوبستريت_الجيبرا_ب_2_ناميد_تابل": "substrait.algebra_pb2.NamedTable",
    "سوبستريت_الجيبرا_ب_2_ناميد_وبجيكت_اكتب": "substrait.algebra_pb2.NamedObjectWrite",
    "سوبستريت_الجيبرا_ب_2_نيستيد_لوب_اربط_ريل": "substrait.algebra_pb2.NestedLoopJoinRel",
    "سوبستريت_الجيبرا_ب_2_هاش_اربط_ريل": "substrait.algebra_pb2.HashJoinRel",
    "سوبستريت_الجيبرا_ب_2_يكسباند_ريل": "substrait.algebra_pb2.ExpandRel",
    "سوبستريت_الجيبرا_ب_2_يكسبريسيون": "substrait.algebra_pb2.Expression",
    "سوبستريت_الجيبرا_ب_2_يكستشانج_ريل": "substrait.algebra_pb2.ExchangeRel",
    "سوبستريت_الجيبرا_ب_2_يكستينسيون_سينجل_ريل": "substrait.algebra_pb2.ExtensionSingleRel",
    "سوبستريت_الجيبرا_ب_2_يكستينسيون_ليف_ريل": "substrait.algebra_pb2.ExtensionLeafRel",
    "سوبستريت_الجيبرا_ب_2_يكستينسيون_مولتي_ريل": "substrait.algebra_pb2.ExtensionMultiRel",
    "سوبستريت_الجيبرا_ب_2_يكستينسيون_وبجيكت": "substrait.algebra_pb2.ExtensionObject",
    "سوبستريت_بلان_ب_2_بلان": "substrait.plan_pb2.Plan",
    "سوبستريت_بلان_ب_2_بلان_ريل": "substrait.plan_pb2.PlanRel",
    "سوبستريت_بلان_ب_2_بلان_فيرسيون": "substrait.plan_pb2.PlanVersion",
    "سوبستريت_بلان_ب_2_ديناميك_باراميتير_بيندينج": "substrait.plan_pb2.DynamicParameterBinding",
    "سوبستريت_بلان_ب_2_فيرسيون": "substrait.plan_pb2.Version",
    "سوبستريت_بلان_ب_2_يكسيكوتيون_بيهافيور": "substrait.plan_pb2.ExecutionBehavior",
    "سوبستريت_بويلديرس_نوع_بريسيسيون_تيميستامب": "substrait.builders.type.precision_timestamp",
    "سوبستريت_بويلديرس_نوع_بريسيسيون_تيميستامب_تز": "substrait.builders.type.precision_timestamp_tz",
    "سوبستريت_بويلديرس_نوع_بريسيسيون_وقت": "substrait.builders.type.precision_time",
    "سوبستريت_بويلديرس_نوع_بولين": "substrait.builders.type.boolean",
    "سوبستريت_بويلديرس_نوع_بيناري": "substrait.builders.type.binary",
    "سوبستريت_بويلديرس_نوع_تاريخ": "substrait.builders.type.date",
    "سوبستريت_بويلديرس_نوع_ثابت_بيناري": "substrait.builders.type.fixed_binary",
    "سوبستريت_بويلديرس_نوع_ثابت_حرف": "substrait.builders.type.fixed_char",
    "سوبستريت_بويلديرس_نوع_ديسيمال": "substrait.builders.type.decimal",
    "سوبستريت_بويلديرس_نوع_ستروكت": "substrait.builders.type.struct",
    "سوبستريت_بويلديرس_نوع_طبّق": "substrait.builders.type.map",
    "سوبستريت_بويلديرس_نوع_فار_حرف": "substrait.builders.type.var_char",
    "سوبستريت_بويلديرس_نوع_فب_32": "substrait.builders.type.fp32",
    "سوبستريت_بويلديرس_نوع_فب_64": "substrait.builders.type.fp64",
    "سوبستريت_بويلديرس_نوع_قائمة": "substrait.builders.type.list",
    "سوبستريت_بويلديرس_نوع_ناميد_ستروكت": "substrait.builders.type.named_struct",
    "سوبستريت_بويلديرس_نوع_نص": "substrait.builders.type.string",
    "سوبستريت_بويلديرس_نوع_وسير_ديفينيد": "substrait.builders.type.user_defined",
    "سوبستريت_بويلديرس_نوع_ويد": "substrait.builders.type.uuid",
    "سوبستريت_بويلديرس_نوع_ي_16": "substrait.builders.type.i16",
    "سوبستريت_بويلديرس_نوع_ي_32": "substrait.builders.type.i32",
    "سوبستريت_بويلديرس_نوع_ي_64": "substrait.builders.type.i64",
    "سوبستريت_بويلديرس_نوع_ي_8": "substrait.builders.type.i8",
    "سوبستريت_بويلديرس_نوع_ينتيرفال_سنة": "substrait.builders.type.interval_year",
    "سوبستريت_بويلديرس_نوع_ينتيرفال_كومباوند": "substrait.builders.type.interval_compound",
    "سوبستريت_بويلديرس_نوع_ينتيرفال_يوم": "substrait.builders.type.interval_day",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_اجريجات_فونكتيون": "substrait.simple_extension_utils.build_aggregate_function",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_ارج": "substrait.simple_extension_utils.build_arg",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_خيارات": "substrait.simple_extension_utils.build_options",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_ديبريكاتيون_ستاتوس": "substrait.simple_extension_utils.build_deprecation_status",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_سكالار_فونكتيون": "substrait.simple_extension_utils.build_scalar_function",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_سيمبل_يكستينسيونس": "substrait.simple_extension_utils.build_simple_extensions",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_فارياديك_بيهافيور": "substrait.simple_extension_utils.build_variadic_behavior",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نافذة_فونكتيون": "substrait.simple_extension_utils.build_window_function",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نوع_فارياتيون": "substrait.simple_extension_utils.build_type_variation",
    "سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نوع_موديل": "substrait.simple_extension_utils.build_type_model",
    "سوبستريت_نوع_ب_2_ناميد_ستروكت": "substrait.type_pb2.NamedStruct",
    "سوبستريت_نوع_ب_2_نوع": "substrait.type_pb2.Type",
    "سوبستريت_نوع_ب_2_نوع_الياس": "substrait.type_pb2.TypeAlias",
    "سوبستريت_نوع_ينفيرينك_اربط_اوتبوت_ناميس": "substrait.type_inference.join_output_names",
    "سوبستريت_نوع_ينفيرينك_ريميمبير_ريل_اوتبوت_ستشيما": "substrait.type_inference.remember_rel_output_schema",
    "سوبستريت_نوع_ينفيرينك_ستشيما_ميمو_سكوب": "substrait.type_inference.schema_memo_scope",
    "سوبستريت_نوع_ينفيرينك_لامبدا_ديبث": "substrait.type_inference.lambda_depth",
    "سوبستريت_نوع_ينفيرينك_لامبدا_سكوب": "substrait.type_inference.lambda_scope",
    "سوبستريت_نوع_ينفيرينك_ينفير_بلان_ستشيما": "substrait.type_inference.infer_plan_schema",
    "سوبستريت_نوع_ينفيرينك_ينفير_ريل_ستشيما": "substrait.type_inference.infer_rel_schema",
    "سوبستريت_نوع_ينفيرينك_ينفير_ليتيرال_نوع": "substrait.type_inference.infer_literal_type",
    "سوبستريت_نوع_ينفيرينك_ينفير_نيستيد_نوع": "substrait.type_inference.infer_nested_type",
    "سوبستريت_نوع_ينفيرينك_ينفير_يكسبريسيون_نوع": "substrait.type_inference.infer_expression_type",
    "سوبستريت_نوع_ينفيرينك_ينفير_يكستينديد_يكسبريسيون_ستشيما": "substrait.type_inference.infer_extended_expression_schema",
    "سوبستريت_وتيلس_إلى_يد_باسيد_اوتير_ريفيرينسيس": "substrait.utils.to_id_based_outer_references",
    "سوبستريت_وتيلس_بلان_سوبتريس": "substrait.utils.plan_subtrees",
    "سوبستريت_وتيلس_تشيلد_ريلس": "substrait.utils.child_rels",
    "سوبستريت_وتيلس_تكرار_بلان_ريلس": "substrait.utils.iter_plan_rels",
    "سوبستريت_وتيلس_توب_ليفيل_ناميس": "substrait.utils.top_level_names",
    "سوبستريت_وتيلس_ديتاتشيد_ديتاتش": "substrait.utils.detached.detach",
    "سوبستريت_وتيلس_ديتاتشيد_ريسولف_بريسينت_تابليس": "substrait.utils.detached.resolve_present_tables",
    "سوبستريت_وتيلس_ديتاتشيد_ريسولف_ديتاتشيد": "substrait.utils.detached.resolve_detached",
    "سوبستريت_وتيلس_ديتاتشيد_ريسولف_فور_بويلدينج": "substrait.utils.detached.resolve_for_building",
    "سوبستريت_وتيلس_ديسبلي_بريتي_برينت_بلان": "substrait.utils.display.pretty_print_plan",
    "سوبستريت_وتيلس_ديسبلي_بريتي_برينت_يكسبريسيون": "substrait.utils.display.pretty_print_expression",
    "سوبستريت_وتيلس_ديسبلي_بلان_برينتير": "substrait.utils.display.PlanPrinter",
    "سوبستريت_وتيلس_ديسبلي_بلان_برينتير_برينت_بلان": "substrait.utils.display.PlanPrinter.print_plan",
    "سوبستريت_وتيلس_ديسبلي_بلان_برينتير_برينت_يكسبريسيون": "substrait.utils.display.PlanPrinter.print_expression",
    "سوبستريت_وتيلس_ديسبلي_بلان_برينتير_سترينجيفي_بلان": "substrait.utils.display.PlanPrinter.stringify_plan",
    "سوبستريت_وتيلس_ديسبلي_بلان_برينتير_سترينجيفي_يكسبريسيون": "substrait.utils.display.PlanPrinter.stringify_expression",
    "سوبستريت_وتيلس_ديسبلي_كولورس": "substrait.utils.display.Colors",
    "سوبستريت_وتيلس_ريباس_ريفيرينك_وردينالس": "substrait.utils.rebase_reference_ordinals",
    "سوبستريت_وتيلس_ريل_انتشور_من": "substrait.utils.rel_anchor_of",
    "سوبستريت_وتيلس_ريماب_فونكتيون_ريفيرينسيس": "substrait.utils.remap_function_references",
    "سوبستريت_وتيلس_ميرج_يكستينسيون_ديكلاراتيونس": "substrait.utils.merge_extension_declarations",
    "سوبستريت_وتيلس_ميرج_يكستينسيون_ورنس": "substrait.utils.merge_extension_urns",
    "سوبستريت_وتيلس_ميرج_يكستينسيونس_ينتو": "substrait.utils.merge_extensions_into",
    "سوبستريت_وتيلس_نوع_نوم_ناميس": "substrait.utils.type_num_names",
    "سوبستريت_وتيلس_ينلين_ريفيرينك_ريلس": "substrait.utils.inline_reference_rels",
    "سوبستريت_يكستينديد_يكسبريسيون_ب_2_يكسبريسيون_ريفيرينك": "substrait.extended_expression_pb2.ExpressionReference",
    "سوبستريت_يكستينديد_يكسبريسيون_ب_2_يكستينديد_يكسبريسيون": "substrait.extended_expression_pb2.ExtendedExpression",
}

SUBSTRAIT_CONSTS = {
    "سوبستريت_الجيبرا_ب_2_FETCH_MODE_ROWS_ONLY": "substrait.algebra_pb2.FETCH_MODE_ROWS_ONLY",
    "سوبستريت_الجيبرا_ب_2_FETCH_MODE_WITH_TIES": "substrait.algebra_pb2.FETCH_MODE_WITH_TIES",
    "سوبستريت_الجيبرا_ب_2_FETCH_MODE_ونسبيسيفيد": "substrait.algebra_pb2.FETCH_MODE_UNSPECIFIED",
    "سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ونسبيسيفيد": "substrait.algebra_pb2.AGGREGATION_PHASE_UNSPECIFIED",
    "سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينتيرميديات_TO_نتيجة": "substrait.algebra_pb2.AGGREGATION_PHASE_INTERMEDIATE_TO_RESULT",
    "سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينتيرميديات_TO_ينتيرميديات": "substrait.algebra_pb2.AGGREGATION_PHASE_INTERMEDIATE_TO_INTERMEDIATE",
    "سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينيتيال_TO_نتيجة": "substrait.algebra_pb2.AGGREGATION_PHASE_INITIAL_TO_RESULT",
    "سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينيتيال_TO_ينتيرميديات": "substrait.algebra_pb2.AGGREGATION_PHASE_INITIAL_TO_INTERMEDIATE",
    "سوبستريت_بروتو_FETCH_MODE_ROWS_ONLY": "substrait.proto.FETCH_MODE_ROWS_ONLY",
    "سوبستريت_بروتو_FETCH_MODE_WITH_TIES": "substrait.proto.FETCH_MODE_WITH_TIES",
    "سوبستريت_بروتو_FETCH_MODE_ونسبيسيفيد": "substrait.proto.FETCH_MODE_UNSPECIFIED",
    "سوبستريت_بروتو_اجريجاتيون_PHASE_ونسبيسيفيد": "substrait.proto.AGGREGATION_PHASE_UNSPECIFIED",
    "سوبستريت_بروتو_اجريجاتيون_PHASE_ينتيرميديات_TO_نتيجة": "substrait.proto.AGGREGATION_PHASE_INTERMEDIATE_TO_RESULT",
    "سوبستريت_بروتو_اجريجاتيون_PHASE_ينتيرميديات_TO_ينتيرميديات": "substrait.proto.AGGREGATION_PHASE_INTERMEDIATE_TO_INTERMEDIATE",
    "سوبستريت_بروتو_اجريجاتيون_PHASE_ينيتيال_TO_نتيجة": "substrait.proto.AGGREGATION_PHASE_INITIAL_TO_RESULT",
    "سوبستريت_بروتو_اجريجاتيون_PHASE_ينيتيال_TO_ينتيرميديات": "substrait.proto.AGGREGATION_PHASE_INITIAL_TO_INTERMEDIATE",
    "سوبستريت_نوع_ب_2_نوع_نولابيليتي_نولابل": "substrait.type_pb2.Type.NULLABILITY_NULLABLE",
    "سوبستريت_نوع_ينفيرينك_JOIN_MARK_كولومن_NAME": "substrait.type_inference.JOIN_MARK_COLUMN_NAME",
    "سوبستريت_وتيلس_ديتاتشيد_افتراضي_MAX_DEPTH": "substrait.utils.detached.DEFAULT_MAX_DEPTH",
    "سوبستريت_وتيلس_ديسبلي_كولورس_BLUE": "substrait.utils.display.Colors.BLUE",
    "سوبستريت_وتيلس_ديسبلي_كولورس_BOLD": "substrait.utils.display.Colors.BOLD",
    "سوبستريت_وتيلس_ديسبلي_كولورس_CYAN": "substrait.utils.display.Colors.CYAN",
    "سوبستريت_وتيلس_ديسبلي_كولورس_GRAY": "substrait.utils.display.Colors.GRAY",
    "سوبستريت_وتيلس_ديسبلي_كولورس_GREEN": "substrait.utils.display.Colors.GREEN",
    "سوبستريت_وتيلس_ديسبلي_كولورس_RED": "substrait.utils.display.Colors.RED",
    "سوبستريت_وتيلس_ديسبلي_كولورس_RESET": "substrait.utils.display.Colors.RESET",
    "سوبستريت_وتيلس_ديسبلي_كولورس_WHITE": "substrait.utils.display.Colors.WHITE",
    "سوبستريت_وتيلس_ديسبلي_كولورس_ماجينتا": "substrait.utils.display.Colors.MAGENTA",
    "سوبستريت_وتيلس_ديسبلي_كولورس_يلو": "substrait.utils.display.Colors.YELLOW",
}

IMPORT_MODULES = ['substrait', 'substrait.algebra_pb2', 'substrait.builders.type', 'substrait.extended_expression_pb2', 'substrait.plan_pb2', 'substrait.proto', 'substrait.simple_extension_utils', 'substrait.type_inference', 'substrait.type_pb2', 'substrait.utils', 'substrait.utils.detached', 'substrait.utils.display']
IMPORT_CHECK = r"(?<![\w.])(?:substrait)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUBSTRAIT_HELP = [
    "# substrait - مكتبة substrait للغة APL",
]

_SUBSTRAIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _substrait_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUBSTRAIT_CONSTS:
        return SUBSTRAIT_CONSTS[word]
    if word in SUBSTRAIT_FUNCS:
        return SUBSTRAIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUBSTRAIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUBSTRAIT_TOKEN.sub(_substrait_replace, text)
