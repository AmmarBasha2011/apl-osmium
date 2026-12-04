# مكتبة osmium للغة APL

مكتبة osmium للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `osmium`.

## التثبيت

```
عمار مكتبة تحميل osmium
```

أو من داخل مشروعك:

```apl
استورد osmium
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `osmium`، فلازم تكون متسطبة:

```
pip install osmium
```

## الكلمات اللي بتضيفها

**173 عنصراً عربياً** (الدوال: 169، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسميوم_اري_اري_ماناجير` | `osmium.area.AreaManager` | دالة |
| `وسميوم_اري_اري_ماناجير_أول_باس_هاندلير` | `osmium.area.AreaManager.first_pass_handler` | دالة |
| `وسميوم_اري_اري_ماناجير_بوفير_هاندلير` | `osmium.area.AreaManagerBufferHandler` | دالة |
| `وسميوم_اري_اري_ماناجير_ثانية_باس_إلى_بوفير` | `osmium.area.AreaManager.second_pass_to_buffer` | دالة |
| `وسميوم_اري_اري_ماناجير_ثانية_باس_هاندلير` | `osmium.area.AreaManager.second_pass_handler` | دالة |
| `وسميوم_اري_اري_ماناجير_ثانية_باس_هاندلير_2` | `osmium.area.AreaManagerSecondPassHandler` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير` | `osmium.back_reference_writer.BackReferenceWriter` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف` | `osmium.back_reference_writer.BackReferenceWriter.add` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_ريلاتيون` | `osmium.back_reference_writer.BackReferenceWriter.add_relation` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_نود` | `osmium.back_reference_writer.BackReferenceWriter.add_node` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_وي` | `osmium.back_reference_writer.BackReferenceWriter.add_way` | دالة |
| `وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أغلق` | `osmium.back_reference_writer.BackReferenceWriter.close` | دالة |
| `وسميوم_تولس_بيوسميوم_جلب_تشانجيس_اكتب_نهاية_تسلسل` | `osmium.tools.pyosmium_get_changes.write_end_sequence` | دالة |
| `وسميوم_تولس_بيوسميوم_جلب_تشانجيس_بيوسميوم_جلب_تشانجيس` | `osmium.tools.pyosmium_get_changes.pyosmium_get_changes` | دالة |
| `وسميوم_تولس_بيوسميوم_جلب_تشانجيس_جلب_ارج_بارسير` | `osmium.tools.pyosmium_get_changes.get_arg_parser` | دالة |
| `وسميوم_تولس_بيوسميوم_جلب_تشانجيس_مين` | `osmium.tools.pyosmium_get_changes.main` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_بيوسميوم_وب_إلى_تاريخ` | `osmium.tools.pyosmium_up_to_date.pyosmium_up_to_date` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_جلب_ارج_بارسير` | `osmium.tools.pyosmium_up_to_date.get_arg_parser` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_حدّث_فروم_كوستوم_سيرفير` | `osmium.tools.pyosmium_up_to_date.update_from_custom_server` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_حدّث_فروم_وسم_سيرفير` | `osmium.tools.pyosmium_up_to_date.update_from_osm_server` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_كومبوت_بدء_بوينت` | `osmium.tools.pyosmium_up_to_date.compute_start_point` | دالة |
| `وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_مين` | `osmium.tools.pyosmium_up_to_date.main` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء` | `osmium.tools.common.ReplicationStart` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء_جلب_تسلسل` | `osmium.tools.common.ReplicationStart.get_sequence` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء_جلب_نهاية_تسلسل` | `osmium.tools.common.ReplicationStart.get_end_sequence` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_تاريخ` | `osmium.tools.common.ReplicationStart.from_date` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_وسم_ملف` | `osmium.tools.common.ReplicationStart.from_osm_file` | دالة |
| `وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_يد` | `osmium.tools.common.ReplicationStart.from_id` | دالة |
| `وسميوم_جيوم_WKB_فاكتوري` | `osmium.geom.WKBFactory` | دالة |
| `وسميوم_جيوم_WKB_فاكتوري_إنشاء_بوينت` | `osmium.geom.WKBFactory.create_point` | دالة |
| `وسميوم_جيوم_WKB_فاكتوري_إنشاء_لينيسترينج` | `osmium.geom.WKBFactory.create_linestring` | دالة |
| `وسميوم_جيوم_WKB_فاكتوري_إنشاء_مولتيبوليجون` | `osmium.geom.WKBFactory.create_multipolygon` | دالة |
| `وسميوم_جيوم_WKT_فاكتوري` | `osmium.geom.WKTFactory` | دالة |
| `وسميوم_جيوم_WKT_فاكتوري_إنشاء_بوينت` | `osmium.geom.WKTFactory.create_point` | دالة |
| `وسميوم_جيوم_WKT_فاكتوري_إنشاء_لينيسترينج` | `osmium.geom.WKTFactory.create_linestring` | دالة |
| `وسميوم_جيوم_WKT_فاكتوري_إنشاء_مولتيبوليجون` | `osmium.geom.WKTFactory.create_multipolygon` | دالة |
| `وسميوم_جيوم_جيو_JSON_فاكتوري` | `osmium.geom.GeoJSONFactory` | دالة |
| `وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_بوينت` | `osmium.geom.GeoJSONFactory.create_point` | دالة |
| `وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_لينيسترينج` | `osmium.geom.GeoJSONFactory.create_linestring` | دالة |
| `وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_مولتيبوليجون` | `osmium.geom.GeoJSONFactory.create_multipolygon` | دالة |
| `وسميوم_جيوم_ديريكتيون` | `osmium.geom.direction` | دالة |
| `وسميوم_جيوم_كورديناتيس` | `osmium.geom.Coordinates` | دالة |
| `وسميوم_جيوم_كورديناتيس_فاليد` | `osmium.geom.Coordinates.valid` | دالة |
| `وسميوم_جيوم_وس_نوديس` | `osmium.geom.use_nodes` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_دونلود_نتيجة` | `osmium.replication.server.DownloadResult` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير` | `osmium.replication.server.ReplicationServer` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_أغلق` | `osmium.replication.server.ReplicationServer.close` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ابلي_ديفس` | `osmium.replication.server.ReplicationServer.apply_diffs` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ابلي_ديفس_إلى_ملف` | `osmium.replication.server.ReplicationServer.apply_diffs_to_file` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_افتح_ورل` | `osmium.replication.server.ReplicationServer.open_url` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_تيميستامب_إلى_تسلسل` | `osmium.replication.server.ReplicationServer.timestamp_to_sequence` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_حالة_معلومات` | `osmium.replication.server.ReplicationServer.get_state_info` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_حالة_ورل` | `osmium.replication.server.ReplicationServer.get_state_url` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_ديف_بلوك` | `osmium.replication.server.ReplicationServer.get_diff_block` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_ديف_ورل` | `osmium.replication.server.ReplicationServer.get_diff_url` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ضبط_ريكويست_باراميتير` | `osmium.replication.server.ReplicationServer.set_request_parameter` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_كوليكت_ديفس` | `osmium.replication.server.ReplicationServer.collect_diffs` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ماك_ريكويست` | `osmium.replication.server.ReplicationServer.make_request` | دالة |
| `وسميوم_ريبليكاتيون_سيرفير_وسموسيس_حالة` | `osmium.replication.server.OsmosisState` | دالة |
| `وسميوم_ريبليكاتيون_وتيلس_جلب_ريبليكاتيون_هيدير` | `osmium.replication.utils.get_replication_header` | دالة |
| `وسميوم_ريبليكاتيون_وتيلس_ريبليكاتيون_هيدير` | `osmium.replication.utils.ReplicationHeader` | دالة |
| `وسميوم_سيمبل_هاندلير_سيمبل_هاندلير` | `osmium.simple_handler.SimpleHandler` | دالة |
| `وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ابلي_بوفير` | `osmium.simple_handler.SimpleHandler.apply_buffer` | دالة |
| `وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ابلي_ملف` | `osmium.simple_handler.SimpleHandler.apply_file` | دالة |
| `وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ينابليد_فور` | `osmium.simple_handler.SimpleHandler.enabled_for` | دالة |
| `وسميوم_صفّي_تاج_صفّي` | `osmium.filter.TagFilter` | دالة |
| `وسميوم_صفّي_جيو_ينتيرفاك_صفّي` | `osmium.filter.GeoInterfaceFilter` | دالة |
| `وسميوم_صفّي_مفتاح_صفّي` | `osmium.filter.KeyFilter` | دالة |
| `وسميوم_صفّي_يد_صفّي` | `osmium.filter.IdFilter` | دالة |
| `وسميوم_صفّي_يمبتي_تاج_صفّي` | `osmium.filter.EmptyTagFilter` | دالة |
| `وسميوم_صفّي_ينتيتي_صفّي` | `osmium.filter.EntityFilter` | دالة |
| `وسميوم_فهرس_لوكاتيون_تابل` | `osmium.index.LocationTable` | دالة |
| `وسميوم_فهرس_لوكاتيون_تابل_امسح` | `osmium.index.LocationTable.clear` | دالة |
| `وسميوم_فهرس_لوكاتيون_تابل_جلب` | `osmium.index.LocationTable.get` | دالة |
| `وسميوم_فهرس_لوكاتيون_تابل_ضبط` | `osmium.index.LocationTable.set` | دالة |
| `وسميوم_فهرس_لوكاتيون_تابل_وسيد_ميموري` | `osmium.index.LocationTable.used_memory` | دالة |
| `وسميوم_فهرس_يد_ضبط` | `osmium.index.IdSet` | دالة |
| `وسميوم_فهرس_يد_ضبط_امسح` | `osmium.index.IdSet.clear` | دالة |
| `وسميوم_فهرس_يد_ضبط_جلب` | `osmium.index.IdSet.get` | دالة |
| `وسميوم_فهرس_يد_ضبط_ضبط` | `osmium.index.IdSet.set` | دالة |
| `وسميوم_فهرس_يد_ضبط_ونسيت` | `osmium.index.IdSet.unset` | دالة |
| `وسميوم_فهرس_يد_ضبط_يمبتي` | `osmium.index.IdSet.empty` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير` | `osmium.forward_reference_writer.ForwardReferenceWriter` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف` | `osmium.forward_reference_writer.ForwardReferenceWriter.add` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_ريلاتيون` | `osmium.forward_reference_writer.ForwardReferenceWriter.add_relation` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_نود` | `osmium.forward_reference_writer.ForwardReferenceWriter.add_node` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_وي` | `osmium.forward_reference_writer.ForwardReferenceWriter.add_way` | دالة |
| `وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أغلق` | `osmium.forward_reference_writer.ForwardReferenceWriter.close` | دالة |
| `وسميوم_ملف_بروسيسور_اضمم_بروسيسورس` | `osmium.file_processor.zip_processors` | دالة |
| `وسميوم_ملف_بروسيسور_ملف_بروسيسور` | `osmium.file_processor.FileProcessor` | دالة |
| `وسميوم_ملف_بروسيسور_ملف_بروسيسور_هاندلير_فور_فيلتيريد` | `osmium.file_processor.FileProcessor.handler_for_filtered` | دالة |
| `وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_اريس` | `osmium.file_processor.FileProcessor.with_areas` | دالة |
| `وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_صفّي` | `osmium.file_processor.FileProcessor.with_filter` | دالة |
| `وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_لوكاتيونس` | `osmium.file_processor.FileProcessor.with_locations` | دالة |
| `وسميوم_هيلبير_اكتب_هاندلير` | `osmium.helper.WriteHandler` | دالة |
| `وسميوم_هيلبير_ماك_سيمبل_هاندلير` | `osmium.helper.make_simple_handler` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت` | `osmium.osm.types.OSMObject` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_بوسيتيف_يد` | `osmium.osm.types.OSMObject.positive_id` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_نوع_نص` | `osmium.osm.types.OSMObject.type_str` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_هل_اري` | `osmium.osm.types.OSMObject.is_area` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_هل_ريلاتيون` | `osmium.osm.types.OSMObject.is_relation` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_هل_نود` | `osmium.osm.types.OSMObject.is_node` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_هل_وي` | `osmium.osm.types.OSMObject.is_way` | دالة |
| `وسميوم_وسم_أنواع_OSM_وبجيكت_وسير_هل_انونيماوس` | `osmium.osm.types.OSMObject.user_is_anonymous` | دالة |
| `وسميوم_وسم_أنواع_اري` | `osmium.osm.types.Area` | دالة |
| `وسميوم_وسم_أنواع_اري_اوتير_رينجس` | `osmium.osm.types.Area.outer_rings` | دالة |
| `وسميوم_وسم_أنواع_اري_فروم_وي` | `osmium.osm.types.Area.from_way` | دالة |
| `وسميوم_وسم_أنواع_اري_نوع_نص` | `osmium.osm.types.Area.type_str` | دالة |
| `وسميوم_وسم_أنواع_اري_نوم_رينجس` | `osmium.osm.types.Area.num_rings` | دالة |
| `وسميوم_وسم_أنواع_اري_هل_مولتيبوليجون` | `osmium.osm.types.Area.is_multipolygon` | دالة |
| `وسميوم_وسم_أنواع_اري_وريج_يد` | `osmium.osm.types.Area.orig_id` | دالة |
| `وسميوم_وسم_أنواع_اري_ينير_رينجس` | `osmium.osm.types.Area.inner_rings` | دالة |
| `وسميوم_وسم_أنواع_اوتير_رينج` | `osmium.osm.types.OuterRing` | دالة |
| `وسميوم_وسم_أنواع_اوتير_رينج_مكرر` | `osmium.osm.types.OuterRingIterator` | دالة |
| `وسميوم_وسم_أنواع_تاج` | `osmium.osm.types.Tag` | دالة |
| `وسميوم_وسم_أنواع_تاج_قائمة` | `osmium.osm.types.TagList` | دالة |
| `وسميوم_وسم_أنواع_تاج_قائمة_جلب` | `osmium.osm.types.TagList.get` | دالة |
| `وسميوم_وسم_أنواع_تاج_مكرر` | `osmium.osm.types.TagIterator` | دالة |
| `وسميوم_وسم_أنواع_تشانجيسيت` | `osmium.osm.types.Changeset` | دالة |
| `وسميوم_وسم_أنواع_تشانجيسيت_نوع_نص` | `osmium.osm.types.Changeset.type_str` | دالة |
| `وسميوم_وسم_أنواع_تشانجيسيت_وسير_هل_انونيماوس` | `osmium.osm.types.Changeset.user_is_anonymous` | دالة |
| `وسميوم_وسم_أنواع_ريلاتيون` | `osmium.osm.types.Relation` | دالة |
| `وسميوم_وسم_أنواع_ريلاتيون_ريبلاك` | `osmium.osm.types.Relation.replace` | دالة |
| `وسميوم_وسم_أنواع_ريلاتيون_ميمبير` | `osmium.osm.types.RelationMember` | دالة |
| `وسميوم_وسم_أنواع_ريلاتيون_ميمبير_قائمة` | `osmium.osm.types.RelationMemberList` | دالة |
| `وسميوم_وسم_أنواع_ريلاتيون_نوع_نص` | `osmium.osm.types.Relation.type_str` | دالة |
| `وسميوم_وسم_أنواع_ميمبير_مكرر` | `osmium.osm.types.MemberIterator` | دالة |
| `وسميوم_وسم_أنواع_نود` | `osmium.osm.types.Node` | دالة |
| `وسميوم_وسم_أنواع_نود_ريبلاك` | `osmium.osm.types.Node.replace` | دالة |
| `وسميوم_وسم_أنواع_نود_ريف` | `osmium.osm.types.NodeRef` | دالة |
| `وسميوم_وسم_أنواع_نود_ريف_قائمة` | `osmium.osm.types.NodeRefList` | دالة |
| `وسميوم_وسم_أنواع_نود_ريف_قائمة_نهاية_هاف_سام_لوكاتيون` | `osmium.osm.types.NodeRefList.ends_have_same_location` | دالة |
| `وسميوم_وسم_أنواع_نود_ريف_قائمة_نهاية_هاف_سام_يد` | `osmium.osm.types.NodeRefList.ends_have_same_id` | دالة |
| `وسميوم_وسم_أنواع_نود_ريف_قائمة_هل_كلوسيد` | `osmium.osm.types.NodeRefList.is_closed` | دالة |
| `وسميوم_وسم_أنواع_نود_نوع_نص` | `osmium.osm.types.Node.type_str` | دالة |
| `وسميوم_وسم_أنواع_وي` | `osmium.osm.types.Way` | دالة |
| `وسميوم_وسم_أنواع_وي_ريبلاك` | `osmium.osm.types.Way.replace` | دالة |
| `وسميوم_وسم_أنواع_وي_نهاية_هاف_سام_لوكاتيون` | `osmium.osm.types.Way.ends_have_same_location` | دالة |
| `وسميوم_وسم_أنواع_وي_نهاية_هاف_سام_يد` | `osmium.osm.types.Way.ends_have_same_id` | دالة |
| `وسميوم_وسم_أنواع_وي_نود_قائمة` | `osmium.osm.types.WayNodeList` | دالة |
| `وسميوم_وسم_أنواع_وي_نوع_نص` | `osmium.osm.types.Way.type_str` | دالة |
| `وسميوم_وسم_أنواع_وي_هل_كلوسيد` | `osmium.osm.types.Way.is_closed` | دالة |
| `وسميوم_وسم_أنواع_ينير_رينج` | `osmium.osm.types.InnerRing` | دالة |
| `وسميوم_وسم_أنواع_ينير_رينج_مكرر` | `osmium.osm.types.InnerRingIterator` | دالة |
| `وسميوم_وسم_موتابل_OSM_وبجيكت` | `osmium.osm.mutable.OSMObject` | دالة |
| `وسميوم_وسم_موتابل_إنشاء_موتابل_ريلاتيون` | `osmium.osm.mutable.create_mutable_relation` | دالة |
| `وسميوم_وسم_موتابل_إنشاء_موتابل_نود` | `osmium.osm.mutable.create_mutable_node` | دالة |
| `وسميوم_وسم_موتابل_إنشاء_موتابل_وي` | `osmium.osm.mutable.create_mutable_way` | دالة |
| `وسميوم_وسم_موتابل_ريلاتيون` | `osmium.osm.mutable.Relation` | دالة |
| `وسميوم_وسم_موتابل_نود` | `osmium.osm.mutable.Node` | دالة |
| `وسميوم_وسم_موتابل_وي` | `osmium.osm.mutable.Way` | دالة |
| `وسميوم_يو_ثريد_بول` | `osmium.io.ThreadPool` | دالة |
| `وسميوم_يو_ثريد_بول_كويوي_حجم` | `osmium.io.ThreadPool.queue_size` | دالة |
| `وسميوم_يو_ثريد_بول_كويوي_يمبتي` | `osmium.io.ThreadPool.queue_empty` | دالة |
| `وسميوم_يو_ريدير` | `osmium.io.Reader` | دالة |
| `وسميوم_يو_ريدير_أغلق` | `osmium.io.Reader.close` | دالة |
| `وسميوم_يو_ريدير_هيدير` | `osmium.io.Reader.header` | دالة |
| `وسميوم_يو_ريدير_يوف` | `osmium.io.Reader.eof` | دالة |
| `وسميوم_يو_ملف` | `osmium.io.File` | دالة |
| `وسميوم_يو_ملف_بارس_فورمات` | `osmium.io.File.parse_format` | دالة |
| `وسميوم_يو_ملف_بوفير` | `osmium.io.FileBuffer` | دالة |
| `وسميوم_يو_ملف_بوفير_بارس_فورمات` | `osmium.io.FileBuffer.parse_format` | دالة |
| `وسميوم_يو_هيدير` | `osmium.io.Header` | دالة |
| `وسميوم_يو_هيدير_أضف_بوكس` | `osmium.io.Header.add_box` | دالة |
| `وسميوم_يو_هيدير_بوكس` | `osmium.io.Header.box` | دالة |
| `وسميوم_يو_هيدير_جلب` | `osmium.io.Header.get` | دالة |
| `وسميوم_يو_هيدير_ضبط` | `osmium.io.Header.set` | دالة |
| `وسميوم_يو_وريتير` | `osmium.io.Writer` | دالة |
| `وسميوم_يو_وريتير_أغلق` | `osmium.io.Writer.close` | دالة |
| `وسميوم_سيمبل_هاندلير_TYPE_تشيكينج` | `osmium.simple_handler.TYPE_CHECKING` | ثابت |
| `وسميوم_هيلبير_TYPE_تشيكينج` | `osmium.helper.TYPE_CHECKING` | ثابت |
| `وسميوم_وسم_أنواع_TYPE_تشيكينج` | `osmium.osm.types.TYPE_CHECKING` | ثابت |
| `وسميوم_وسم_موتابل_TYPE_تشيكينج` | `osmium.osm.mutable.TYPE_CHECKING` | ثابت |
