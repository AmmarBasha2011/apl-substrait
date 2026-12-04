# مكتبة substrait للغة APL

مكتبة substrait للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `substrait`.

## التثبيت

```
عمار مكتبة تحميل substrait
```

أو من داخل مشروعك:

```apl
استورد substrait
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `substrait`، فلازم تكون متسطبة:

```
pip install substrait
```

## الكلمات اللي بتضيفها

**149 عنصراً عربياً** (الدوال: 120، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبستريت_الجيبرا_ب_2_اجريجات_ريل` | `substrait.algebra_pb2.AggregateRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_اجريجات_فونكتيون` | `substrait.algebra_pb2.AggregateFunction` | دالة |
| `سوبستريت_الجيبرا_ب_2_اربط_ريل` | `substrait.algebra_pb2.JoinRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_اقرأ_ريل` | `substrait.algebra_pb2.ReadRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_اكتب_ريل` | `substrait.algebra_pb2.WriteRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_بروجيكت_ريل` | `substrait.algebra_pb2.ProjectRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_توب_N_ريل` | `substrait.algebra_pb2.TopNRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_حدّث_ريل` | `substrait.algebra_pb2.UpdateRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_دل_ريل` | `substrait.algebra_pb2.DdlRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ديناميك_باراميتير` | `substrait.algebra_pb2.DynamicParameter` | دالة |
| `سوبستريت_الجيبرا_ب_2_رتّب_ريل` | `substrait.algebra_pb2.SortRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_رتّب_فيلد` | `substrait.algebra_pb2.SortField` | دالة |
| `سوبستريت_الجيبرا_ب_2_ريفيرينك_ريل` | `substrait.algebra_pb2.ReferenceRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ريل` | `substrait.algebra_pb2.Rel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ريل_روت` | `substrait.algebra_pb2.RelRoot` | دالة |
| `سوبستريت_الجيبرا_ب_2_ريل_كومون` | `substrait.algebra_pb2.RelCommon` | دالة |
| `سوبستريت_الجيبرا_ب_2_صفّي_ريل` | `substrait.algebra_pb2.FilterRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ضبط_ريل` | `substrait.algebra_pb2.SetRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_فونكتيون_ارجومينت` | `substrait.algebra_pb2.FunctionArgument` | دالة |
| `سوبستريت_الجيبرا_ب_2_فونكتيون_خيار` | `substrait.algebra_pb2.FunctionOption` | دالة |
| `سوبستريت_الجيبرا_ب_2_فيتش_ريل` | `substrait.algebra_pb2.FetchRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_كروس_ريل` | `substrait.algebra_pb2.CrossRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_كومباريسون_اربط_مفتاح` | `substrait.algebra_pb2.ComparisonJoinKey` | دالة |
| `سوبستريت_الجيبرا_ب_2_كونسيستينت_قسّم_نافذة_ريل` | `substrait.algebra_pb2.ConsistentPartitionWindowRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_لاتيرال_اربط_ريل` | `substrait.algebra_pb2.LateralJoinRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ميرج_اربط_ريل` | `substrait.algebra_pb2.MergeJoinRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_ناميد_تابل` | `substrait.algebra_pb2.NamedTable` | دالة |
| `سوبستريت_الجيبرا_ب_2_ناميد_وبجيكت_اكتب` | `substrait.algebra_pb2.NamedObjectWrite` | دالة |
| `سوبستريت_الجيبرا_ب_2_نيستيد_لوب_اربط_ريل` | `substrait.algebra_pb2.NestedLoopJoinRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_هاش_اربط_ريل` | `substrait.algebra_pb2.HashJoinRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكسباند_ريل` | `substrait.algebra_pb2.ExpandRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكسبريسيون` | `substrait.algebra_pb2.Expression` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكستشانج_ريل` | `substrait.algebra_pb2.ExchangeRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكستينسيون_سينجل_ريل` | `substrait.algebra_pb2.ExtensionSingleRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكستينسيون_ليف_ريل` | `substrait.algebra_pb2.ExtensionLeafRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكستينسيون_مولتي_ريل` | `substrait.algebra_pb2.ExtensionMultiRel` | دالة |
| `سوبستريت_الجيبرا_ب_2_يكستينسيون_وبجيكت` | `substrait.algebra_pb2.ExtensionObject` | دالة |
| `سوبستريت_بلان_ب_2_بلان` | `substrait.plan_pb2.Plan` | دالة |
| `سوبستريت_بلان_ب_2_بلان_ريل` | `substrait.plan_pb2.PlanRel` | دالة |
| `سوبستريت_بلان_ب_2_بلان_فيرسيون` | `substrait.plan_pb2.PlanVersion` | دالة |
| `سوبستريت_بلان_ب_2_ديناميك_باراميتير_بيندينج` | `substrait.plan_pb2.DynamicParameterBinding` | دالة |
| `سوبستريت_بلان_ب_2_فيرسيون` | `substrait.plan_pb2.Version` | دالة |
| `سوبستريت_بلان_ب_2_يكسيكوتيون_بيهافيور` | `substrait.plan_pb2.ExecutionBehavior` | دالة |
| `سوبستريت_بويلديرس_نوع_بريسيسيون_تيميستامب` | `substrait.builders.type.precision_timestamp` | دالة |
| `سوبستريت_بويلديرس_نوع_بريسيسيون_تيميستامب_تز` | `substrait.builders.type.precision_timestamp_tz` | دالة |
| `سوبستريت_بويلديرس_نوع_بريسيسيون_وقت` | `substrait.builders.type.precision_time` | دالة |
| `سوبستريت_بويلديرس_نوع_بولين` | `substrait.builders.type.boolean` | دالة |
| `سوبستريت_بويلديرس_نوع_بيناري` | `substrait.builders.type.binary` | دالة |
| `سوبستريت_بويلديرس_نوع_تاريخ` | `substrait.builders.type.date` | دالة |
| `سوبستريت_بويلديرس_نوع_ثابت_بيناري` | `substrait.builders.type.fixed_binary` | دالة |
| `سوبستريت_بويلديرس_نوع_ثابت_حرف` | `substrait.builders.type.fixed_char` | دالة |
| `سوبستريت_بويلديرس_نوع_ديسيمال` | `substrait.builders.type.decimal` | دالة |
| `سوبستريت_بويلديرس_نوع_ستروكت` | `substrait.builders.type.struct` | دالة |
| `سوبستريت_بويلديرس_نوع_طبّق` | `substrait.builders.type.map` | دالة |
| `سوبستريت_بويلديرس_نوع_فار_حرف` | `substrait.builders.type.var_char` | دالة |
| `سوبستريت_بويلديرس_نوع_فب_32` | `substrait.builders.type.fp32` | دالة |
| `سوبستريت_بويلديرس_نوع_فب_64` | `substrait.builders.type.fp64` | دالة |
| `سوبستريت_بويلديرس_نوع_قائمة` | `substrait.builders.type.list` | دالة |
| `سوبستريت_بويلديرس_نوع_ناميد_ستروكت` | `substrait.builders.type.named_struct` | دالة |
| `سوبستريت_بويلديرس_نوع_نص` | `substrait.builders.type.string` | دالة |
| `سوبستريت_بويلديرس_نوع_وسير_ديفينيد` | `substrait.builders.type.user_defined` | دالة |
| `سوبستريت_بويلديرس_نوع_ويد` | `substrait.builders.type.uuid` | دالة |
| `سوبستريت_بويلديرس_نوع_ي_16` | `substrait.builders.type.i16` | دالة |
| `سوبستريت_بويلديرس_نوع_ي_32` | `substrait.builders.type.i32` | دالة |
| `سوبستريت_بويلديرس_نوع_ي_64` | `substrait.builders.type.i64` | دالة |
| `سوبستريت_بويلديرس_نوع_ي_8` | `substrait.builders.type.i8` | دالة |
| `سوبستريت_بويلديرس_نوع_ينتيرفال_سنة` | `substrait.builders.type.interval_year` | دالة |
| `سوبستريت_بويلديرس_نوع_ينتيرفال_كومباوند` | `substrait.builders.type.interval_compound` | دالة |
| `سوبستريت_بويلديرس_نوع_ينتيرفال_يوم` | `substrait.builders.type.interval_day` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_اجريجات_فونكتيون` | `substrait.simple_extension_utils.build_aggregate_function` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_ارج` | `substrait.simple_extension_utils.build_arg` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_خيارات` | `substrait.simple_extension_utils.build_options` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_ديبريكاتيون_ستاتوس` | `substrait.simple_extension_utils.build_deprecation_status` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_سكالار_فونكتيون` | `substrait.simple_extension_utils.build_scalar_function` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_سيمبل_يكستينسيونس` | `substrait.simple_extension_utils.build_simple_extensions` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_فارياديك_بيهافيور` | `substrait.simple_extension_utils.build_variadic_behavior` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نافذة_فونكتيون` | `substrait.simple_extension_utils.build_window_function` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نوع_فارياتيون` | `substrait.simple_extension_utils.build_type_variation` | دالة |
| `سوبستريت_سيمبل_يكستينسيون_وتيلس_بويلد_نوع_موديل` | `substrait.simple_extension_utils.build_type_model` | دالة |
| `سوبستريت_نوع_ب_2_ناميد_ستروكت` | `substrait.type_pb2.NamedStruct` | دالة |
| `سوبستريت_نوع_ب_2_نوع` | `substrait.type_pb2.Type` | دالة |
| `سوبستريت_نوع_ب_2_نوع_الياس` | `substrait.type_pb2.TypeAlias` | دالة |
| `سوبستريت_نوع_ينفيرينك_اربط_اوتبوت_ناميس` | `substrait.type_inference.join_output_names` | دالة |
| `سوبستريت_نوع_ينفيرينك_ريميمبير_ريل_اوتبوت_ستشيما` | `substrait.type_inference.remember_rel_output_schema` | دالة |
| `سوبستريت_نوع_ينفيرينك_ستشيما_ميمو_سكوب` | `substrait.type_inference.schema_memo_scope` | دالة |
| `سوبستريت_نوع_ينفيرينك_لامبدا_ديبث` | `substrait.type_inference.lambda_depth` | دالة |
| `سوبستريت_نوع_ينفيرينك_لامبدا_سكوب` | `substrait.type_inference.lambda_scope` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_بلان_ستشيما` | `substrait.type_inference.infer_plan_schema` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_ريل_ستشيما` | `substrait.type_inference.infer_rel_schema` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_ليتيرال_نوع` | `substrait.type_inference.infer_literal_type` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_نيستيد_نوع` | `substrait.type_inference.infer_nested_type` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_يكسبريسيون_نوع` | `substrait.type_inference.infer_expression_type` | دالة |
| `سوبستريت_نوع_ينفيرينك_ينفير_يكستينديد_يكسبريسيون_ستشيما` | `substrait.type_inference.infer_extended_expression_schema` | دالة |
| `سوبستريت_وتيلس_إلى_يد_باسيد_اوتير_ريفيرينسيس` | `substrait.utils.to_id_based_outer_references` | دالة |
| `سوبستريت_وتيلس_بلان_سوبتريس` | `substrait.utils.plan_subtrees` | دالة |
| `سوبستريت_وتيلس_تشيلد_ريلس` | `substrait.utils.child_rels` | دالة |
| `سوبستريت_وتيلس_تكرار_بلان_ريلس` | `substrait.utils.iter_plan_rels` | دالة |
| `سوبستريت_وتيلس_توب_ليفيل_ناميس` | `substrait.utils.top_level_names` | دالة |
| `سوبستريت_وتيلس_ديتاتشيد_ديتاتش` | `substrait.utils.detached.detach` | دالة |
| `سوبستريت_وتيلس_ديتاتشيد_ريسولف_بريسينت_تابليس` | `substrait.utils.detached.resolve_present_tables` | دالة |
| `سوبستريت_وتيلس_ديتاتشيد_ريسولف_ديتاتشيد` | `substrait.utils.detached.resolve_detached` | دالة |
| `سوبستريت_وتيلس_ديتاتشيد_ريسولف_فور_بويلدينج` | `substrait.utils.detached.resolve_for_building` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بريتي_برينت_بلان` | `substrait.utils.display.pretty_print_plan` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بريتي_برينت_يكسبريسيون` | `substrait.utils.display.pretty_print_expression` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بلان_برينتير` | `substrait.utils.display.PlanPrinter` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بلان_برينتير_برينت_بلان` | `substrait.utils.display.PlanPrinter.print_plan` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بلان_برينتير_برينت_يكسبريسيون` | `substrait.utils.display.PlanPrinter.print_expression` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بلان_برينتير_سترينجيفي_بلان` | `substrait.utils.display.PlanPrinter.stringify_plan` | دالة |
| `سوبستريت_وتيلس_ديسبلي_بلان_برينتير_سترينجيفي_يكسبريسيون` | `substrait.utils.display.PlanPrinter.stringify_expression` | دالة |
| `سوبستريت_وتيلس_ديسبلي_كولورس` | `substrait.utils.display.Colors` | دالة |
| `سوبستريت_وتيلس_ريباس_ريفيرينك_وردينالس` | `substrait.utils.rebase_reference_ordinals` | دالة |
| `سوبستريت_وتيلس_ريل_انتشور_من` | `substrait.utils.rel_anchor_of` | دالة |
| `سوبستريت_وتيلس_ريماب_فونكتيون_ريفيرينسيس` | `substrait.utils.remap_function_references` | دالة |
| `سوبستريت_وتيلس_ميرج_يكستينسيون_ديكلاراتيونس` | `substrait.utils.merge_extension_declarations` | دالة |
| `سوبستريت_وتيلس_ميرج_يكستينسيون_ورنس` | `substrait.utils.merge_extension_urns` | دالة |
| `سوبستريت_وتيلس_ميرج_يكستينسيونس_ينتو` | `substrait.utils.merge_extensions_into` | دالة |
| `سوبستريت_وتيلس_نوع_نوم_ناميس` | `substrait.utils.type_num_names` | دالة |
| `سوبستريت_وتيلس_ينلين_ريفيرينك_ريلس` | `substrait.utils.inline_reference_rels` | دالة |
| `سوبستريت_يكستينديد_يكسبريسيون_ب_2_يكسبريسيون_ريفيرينك` | `substrait.extended_expression_pb2.ExpressionReference` | دالة |
| `سوبستريت_يكستينديد_يكسبريسيون_ب_2_يكستينديد_يكسبريسيون` | `substrait.extended_expression_pb2.ExtendedExpression` | دالة |
| `سوبستريت_الجيبرا_ب_2_FETCH_MODE_ROWS_ONLY` | `substrait.algebra_pb2.FETCH_MODE_ROWS_ONLY` | ثابت |
| `سوبستريت_الجيبرا_ب_2_FETCH_MODE_WITH_TIES` | `substrait.algebra_pb2.FETCH_MODE_WITH_TIES` | ثابت |
| `سوبستريت_الجيبرا_ب_2_FETCH_MODE_ونسبيسيفيد` | `substrait.algebra_pb2.FETCH_MODE_UNSPECIFIED` | ثابت |
| `سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ونسبيسيفيد` | `substrait.algebra_pb2.AGGREGATION_PHASE_UNSPECIFIED` | ثابت |
| `سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينتيرميديات_TO_نتيجة` | `substrait.algebra_pb2.AGGREGATION_PHASE_INTERMEDIATE_TO_RESULT` | ثابت |
| `سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينتيرميديات_TO_ينتيرميديات` | `substrait.algebra_pb2.AGGREGATION_PHASE_INTERMEDIATE_TO_INTERMEDIATE` | ثابت |
| `سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينيتيال_TO_نتيجة` | `substrait.algebra_pb2.AGGREGATION_PHASE_INITIAL_TO_RESULT` | ثابت |
| `سوبستريت_الجيبرا_ب_2_اجريجاتيون_PHASE_ينيتيال_TO_ينتيرميديات` | `substrait.algebra_pb2.AGGREGATION_PHASE_INITIAL_TO_INTERMEDIATE` | ثابت |
| `سوبستريت_بروتو_FETCH_MODE_ROWS_ONLY` | `substrait.proto.FETCH_MODE_ROWS_ONLY` | ثابت |
| `سوبستريت_بروتو_FETCH_MODE_WITH_TIES` | `substrait.proto.FETCH_MODE_WITH_TIES` | ثابت |
| `سوبستريت_بروتو_FETCH_MODE_ونسبيسيفيد` | `substrait.proto.FETCH_MODE_UNSPECIFIED` | ثابت |
| `سوبستريت_بروتو_اجريجاتيون_PHASE_ونسبيسيفيد` | `substrait.proto.AGGREGATION_PHASE_UNSPECIFIED` | ثابت |
| `سوبستريت_بروتو_اجريجاتيون_PHASE_ينتيرميديات_TO_نتيجة` | `substrait.proto.AGGREGATION_PHASE_INTERMEDIATE_TO_RESULT` | ثابت |
| `سوبستريت_بروتو_اجريجاتيون_PHASE_ينتيرميديات_TO_ينتيرميديات` | `substrait.proto.AGGREGATION_PHASE_INTERMEDIATE_TO_INTERMEDIATE` | ثابت |
| `سوبستريت_بروتو_اجريجاتيون_PHASE_ينيتيال_TO_نتيجة` | `substrait.proto.AGGREGATION_PHASE_INITIAL_TO_RESULT` | ثابت |
| `سوبستريت_بروتو_اجريجاتيون_PHASE_ينيتيال_TO_ينتيرميديات` | `substrait.proto.AGGREGATION_PHASE_INITIAL_TO_INTERMEDIATE` | ثابت |
| `سوبستريت_نوع_ب_2_نوع_نولابيليتي_نولابل` | `substrait.type_pb2.Type.NULLABILITY_NULLABLE` | ثابت |
| `سوبستريت_نوع_ينفيرينك_JOIN_MARK_كولومن_NAME` | `substrait.type_inference.JOIN_MARK_COLUMN_NAME` | ثابت |
| `سوبستريت_وتيلس_ديتاتشيد_افتراضي_MAX_DEPTH` | `substrait.utils.detached.DEFAULT_MAX_DEPTH` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_BLUE` | `substrait.utils.display.Colors.BLUE` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_BOLD` | `substrait.utils.display.Colors.BOLD` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_CYAN` | `substrait.utils.display.Colors.CYAN` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_GRAY` | `substrait.utils.display.Colors.GRAY` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_GREEN` | `substrait.utils.display.Colors.GREEN` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_RED` | `substrait.utils.display.Colors.RED` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_RESET` | `substrait.utils.display.Colors.RESET` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_WHITE` | `substrait.utils.display.Colors.WHITE` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_ماجينتا` | `substrait.utils.display.Colors.MAGENTA` | ثابت |
| `سوبستريت_وتيلس_ديسبلي_كولورس_يلو` | `substrait.utils.display.Colors.YELLOW` | ثابت |
