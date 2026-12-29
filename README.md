Last updated: 2026-12-15

# مكتبة unqlite للغة APL

مكتبة unqlite للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unqlite`.

## التثبيت

```
عمار مكتبة تحميل unqlite
```

أو من داخل مشروعك:

```apl
استورد unqlite
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unqlite`، فلازم تكون متسطبة:

```
pip install medspacy-unqlite
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 70، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونقليت_VM` | `unqlite.VM` | دالة |
| `ونقليت_VM_أغلق` | `unqlite.VM.close` | دالة |
| `ونقليت_VM_جلب_قيمة` | `unqlite.VM.get_value` | دالة |
| `ونقليت_VM_ريسيت` | `unqlite.VM.reset` | دالة |
| `ونقليت_VM_ضبط_قيم` | `unqlite.VM.set_values` | دالة |
| `ونقليت_VM_ضبط_قيمة` | `unqlite.VM.set_value` | دالة |
| `ونقليت_VM_كومبيل` | `unqlite.VM.compile` | دالة |
| `ونقليت_VM_يكسيكوت` | `unqlite.VM.execute` | دالة |
| `ونقليت_ترانساكتيون` | `unqlite.Transaction` | دالة |
| `ونقليت_كورسور` | `unqlite.Cursor` | دالة |
| `ونقليت_كورسور_آخر` | `unqlite.Cursor.last` | دالة |
| `ونقليت_كورسور_أول` | `unqlite.Cursor.first` | دالة |
| `ونقليت_كورسور_ابحث` | `unqlite.Cursor.seek` | دالة |
| `ونقليت_كورسور_احذف` | `unqlite.Cursor.delete` | دالة |
| `ونقليت_كورسور_التالي_ينتري` | `unqlite.Cursor.next_entry` | دالة |
| `ونقليت_كورسور_بريفياوس_ينتري` | `unqlite.Cursor.previous_entry` | دالة |
| `ونقليت_كورسور_ريسيت` | `unqlite.Cursor.reset` | دالة |
| `ونقليت_كورسور_فيتش_ونتيل` | `unqlite.Cursor.fetch_until` | دالة |
| `ونقليت_كورسور_قيمة` | `unqlite.Cursor.value` | دالة |
| `ونقليت_كورسور_مفتاح` | `unqlite.Cursor.key` | دالة |
| `ونقليت_كورسور_هل_فاليد` | `unqlite.Cursor.is_valid` | دالة |
| `ونقليت_كوليكتيون` | `unqlite.Collection` | دالة |
| `ونقليت_كوليكتيون_آخر_ريكورد_يد` | `unqlite.Collection.last_record_id` | دالة |
| `ونقليت_كوليكتيون_أسقط` | `unqlite.Collection.drop` | دالة |
| `ونقليت_كوليكتيون_إنشاء` | `unqlite.Collection.create` | دالة |
| `ونقليت_كوليكتيون_احذف` | `unqlite.Collection.delete` | دالة |
| `ونقليت_كوليكتيون_جلب_ستشيما` | `unqlite.Collection.get_schema` | دالة |
| `ونقليت_كوليكتيون_حدّث` | `unqlite.Collection.update` | دالة |
| `ونقليت_كوليكتيون_خطأ_سجل` | `unqlite.Collection.error_log` | دالة |
| `ونقليت_كوليكتيون_ريسيت_كورسور` | `unqlite.Collection.reset_cursor` | دالة |
| `ونقليت_كوليكتيون_ستور` | `unqlite.Collection.store` | دالة |
| `ونقليت_كوليكتيون_صفّي` | `unqlite.Collection.filter` | دالة |
| `ونقليت_كوليكتيون_ضبط_ستشيما` | `unqlite.Collection.set_schema` | دالة |
| `ونقليت_كوليكتيون_فيتش` | `unqlite.Collection.fetch` | دالة |
| `ونقليت_كوليكتيون_فيتش_كورينت` | `unqlite.Collection.fetch_current` | دالة |
| `ونقليت_كوليكتيون_كريتيون_تاريخ` | `unqlite.Collection.creation_date` | دالة |
| `ونقليت_كوليكتيون_كل` | `unqlite.Collection.all` | دالة |
| `ونقليت_كوليكتيون_كورينت_ريكورد_يد` | `unqlite.Collection.current_record_id` | دالة |
| `ونقليت_كوليكتيون_مكرر` | `unqlite.Collection.iterator` | دالة |
| `ونقليت_كوليكتيون_مكرر_2` | `unqlite.CollectionIterator` | دالة |
| `ونقليت_كوليكتيون_يكسيستس` | `unqlite.Collection.exists` | دالة |
| `ونقليت_كونتيكست` | `unqlite.Context` | دالة |
| `ونقليت_كونتيكست_بوش_نتيجة` | `unqlite.Context.push_result` | دالة |
| `ونقليت_ون_Q_ليت` | `unqlite.UnQLite` | دالة |
| `ونقليت_ون_Q_ليت_أغلق` | `unqlite.UnQLite.close` | دالة |
| `ونقليت_ون_Q_ليت_ألحق` | `unqlite.UnQLite.append` | دالة |
| `ونقليت_ون_Q_ليت_احذف` | `unqlite.UnQLite.delete` | دالة |
| `ونقليت_ون_Q_ليت_افتح` | `unqlite.UnQLite.open` | دالة |
| `ونقليت_ون_Q_ليت_بداية` | `unqlite.UnQLite.begin` | دالة |
| `ونقليت_ون_Q_ليت_ترانساكتيون` | `unqlite.UnQLite.transaction` | دالة |
| `ونقليت_ون_Q_ليت_حدّث` | `unqlite.UnQLite.update` | دالة |
| `ونقليت_ون_Q_ليت_خطأ` | `unqlite.UnQLiteError` | دالة |
| `ونقليت_ون_Q_ليت_ديسابل_اوتوكوميت` | `unqlite.UnQLite.disable_autocommit` | دالة |
| `ونقليت_ون_Q_ليت_رولباك` | `unqlite.UnQLite.rollback` | دالة |
| `ونقليت_ون_Q_ليت_ستور` | `unqlite.UnQLite.store` | دالة |
| `ونقليت_ون_Q_ليت_عشوائي_صحيح` | `unqlite.UnQLite.random_int` | دالة |
| `ونقليت_ون_Q_ليت_عشوائي_نص` | `unqlite.UnQLite.random_string` | دالة |
| `ونقليت_ون_Q_ليت_عناصر` | `unqlite.UnQLite.items` | دالة |
| `ونقليت_ون_Q_ليت_فلوش` | `unqlite.UnQLite.flush` | دالة |
| `ونقليت_ون_Q_ليت_فم` | `unqlite.UnQLite.vm` | دالة |
| `ونقليت_ون_Q_ليت_فيتش` | `unqlite.UnQLite.fetch` | دالة |
| `ونقليت_ون_Q_ليت_قيم` | `unqlite.UnQLite.values` | دالة |
| `ونقليت_ون_Q_ليت_كورسور` | `unqlite.UnQLite.cursor` | دالة |
| `ونقليت_ون_Q_ليت_كوليكتيون` | `unqlite.UnQLite.collection` | دالة |
| `ونقليت_ون_Q_ليت_كوميت` | `unqlite.UnQLite.commit` | دالة |
| `ونقليت_ون_Q_ليت_كوميت_عند_سوكسيس` | `unqlite.UnQLite.commit_on_success` | دالة |
| `ونقليت_ون_Q_ليت_ليب_فيرسيون` | `unqlite.UnQLite.lib_version` | دالة |
| `ونقليت_ون_Q_ليت_مدى` | `unqlite.UnQLite.range` | دالة |
| `ونقليت_ون_Q_ليت_مفاتيح` | `unqlite.UnQLite.keys` | دالة |
| `ونقليت_ون_Q_ليت_يكسيستس` | `unqlite.UnQLite.exists` | دالة |
