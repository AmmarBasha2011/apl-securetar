Last updated: 2026-12-04

# مكتبة securetar للغة APL

مكتبة securetar للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `securetar`.

## التثبيت

```
عمار مكتبة تحميل securetar
```

أو من داخل مشروعك:

```apl
استورد securetar
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `securetar`، فلازم تكون متسطبة:

```
pip install securetar
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 52، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيكوريتار_أضف_ملف_خطأ` | `securetar.AddFileError` | دالة |
| `سيكوريتار_اتوميك_كونتينتس_أضف` | `securetar.atomic_contents_add` | دالة |
| `سيكوريتار_ايس_كبك_تدفق_فاكتوري` | `securetar.AesCbcStreamFactory` | دالة |
| `سيكوريتار_جلب_ارتشيف_أقصى_سيفيرتيكست_حجم` | `securetar.get_archive_max_ciphertext_size` | دالة |
| `سيكوريتار_ديكريبت_ريدير` | `securetar.DecryptReader` | دالة |
| `سيكوريتار_سيفير_تدفق` | `securetar.CipherStream` | دالة |
| `سيكوريتار_سيفير_تدفق_أغلق` | `securetar.CipherStream.close` | دالة |
| `سيكوريتار_سيفير_تدفق_فاكتوري` | `securetar.CipherStreamFactory` | دالة |
| `سيكوريتار_سيفير_ريدير` | `securetar.CipherReader` | دالة |
| `سيكوريتار_سيفير_ريدير_اقرأ` | `securetar.CipherReader.read` | دالة |
| `سيكوريتار_سيفير_نمط` | `securetar.CipherMode` | دالة |
| `سيكوريتار_سيكريت_تدفق_فاكتوري` | `securetar.SecretStreamFactory` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف` | `securetar.SecureTarArchive` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_أغلق` | `securetar.SecureTarArchive.close` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_إنشاء_تار` | `securetar.SecureTarArchive.create_tar` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_افتح` | `securetar.SecureTarArchive.open` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_فاليدات` | `securetar.SecureTarArchive.validate` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_فاليدات_باسورد` | `securetar.SecureTarArchive.validate_password` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_يكستراكت_تار` | `securetar.SecureTarArchive.extract_tar` | دالة |
| `سيكوريتار_سيكور_تار_ارتشيف_يمبورت_تار` | `securetar.SecureTarArchive.import_tar` | دالة |
| `سيكوريتار_سيكور_تار_اقرأ_خطأ` | `securetar.SecureTarReadError` | دالة |
| `سيكوريتار_سيكور_تار_خطأ` | `securetar.SecureTarError` | دالة |
| `سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال` | `securetar.SecureTarDerivedKeyMaterial` | دالة |
| `سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال_V_2` | `securetar.SecureTarDerivedKeyMaterialV2` | دالة |
| `سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال_V_3` | `securetar.SecureTarDerivedKeyMaterialV3` | دالة |
| `سيكوريتار_سيكور_تار_ديكريبت_تدفق` | `securetar.SecureTarDecryptStream` | دالة |
| `سيكوريتار_سيكور_تار_ديكريبت_تدفق_فاليدات` | `securetar.SecureTarDecryptStream.validate` | دالة |
| `سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست` | `securetar.SecureTarRootKeyContext` | دالة |
| `سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست_ديريف_مفتاح_ماتيريال` | `securetar.SecureTarRootKeyContext.derive_key_material` | دالة |
| `سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست_ريستور_مفتاح_ماتيريال` | `securetar.SecureTarRootKeyContext.restore_key_material` | دالة |
| `سيكوريتار_سيكور_تار_ملف` | `securetar.SecureTarFile` | دالة |
| `سيكوريتار_سيكور_تار_ملف_أغلق` | `securetar.SecureTarFile.close` | دالة |
| `سيكوريتار_سيكور_تار_ملف_افتح` | `securetar.SecureTarFile.open` | دالة |
| `سيكوريتار_سيكور_تار_ملف_فاليدات` | `securetar.SecureTarFile.validate` | دالة |
| `سيكوريتار_سيكور_تار_ملف_فاليدات_باسورد` | `securetar.SecureTarFile.validate_password` | دالة |
| `سيكوريتار_سيكور_تار_هيدير` | `securetar.SecureTarHeader` | دالة |
| `سيكوريتار_سيكور_تار_هيدير_إلى_بايتات` | `securetar.SecureTarHeader.to_bytes` | دالة |
| `سيكوريتار_سيكور_تار_هيدير_فروم_بايتات` | `securetar.SecureTarHeader.from_bytes` | دالة |
| `سيكوريتار_سيكور_تار_ينكريبت_تدفق` | `securetar.SecureTarEncryptStream` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_2` | `securetar.KeyDerivationV2` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_2_جلب_مفتاح_ماتيريال` | `securetar.KeyDerivationV2.get_key_material` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_3` | `securetar.KeyDerivationV3` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_3_إنشاء` | `securetar.KeyDerivationV3.create` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_3_جلب_مفتاح_ماتيريال` | `securetar.KeyDerivationV3.get_key_material` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_V_3_فروم_هيدير` | `securetar.KeyDerivationV3.from_header` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_ستراتيجي` | `securetar.KeyDerivationStrategy` | دالة |
| `سيكوريتار_مفتاح_ديريفاتيون_ستراتيجي_جلب_مفتاح_ماتيريال` | `securetar.KeyDerivationStrategy.get_key_material` | دالة |
| `سيكوريتار_ينفاليد_باسورد_خطأ` | `securetar.InvalidPasswordError` | دالة |
| `سيكوريتار_ينكريبت_ريدير` | `securetar.EncryptReader` | دالة |
| `سيكوريتار_ينكريبت_وريتير` | `securetar.EncryptWriter` | دالة |
| `سيكوريتار_ينكريبت_وريتير_اكتب` | `securetar.EncryptWriter.write` | دالة |
| `سيكوريتار_ينير_سيكور_تار_ملف` | `securetar.InnerSecureTarFile` | دالة |
| `سيكوريتار_AES_BLOCK_SIZE` | `securetar.AES_BLOCK_SIZE` | ثابت |
| `سيكوريتار_AES_BLOCK_SIZE_BITS` | `securetar.AES_BLOCK_SIZE_BITS` | ثابت |
| `سيكوريتار_AES_IV_SIZE` | `securetar.AES_IV_SIZE` | ثابت |
| `سيكوريتار_GZIP_MAGIC_BYTES` | `securetar.GZIP_MAGIC_BYTES` | ثابت |
| `سيكوريتار_MOD_READ` | `securetar.MOD_READ` | ثابت |
| `سيكوريتار_MOD_WRITE` | `securetar.MOD_WRITE` | ثابت |
| `سيكوريتار_MOD_يكسكلوسيف` | `securetar.MOD_EXCLUSIVE` | ثابت |
| `سيكوريتار_NSS_TAG_FINAL` | `securetar.NSS_TAG_FINAL` | ثابت |
| `سيكوريتار_NSS_TAG_ميساج` | `securetar.NSS_TAG_MESSAGE` | ثابت |
| `سيكوريتار_TAR_BLOCK_SIZE` | `securetar.TAR_BLOCK_SIZE` | ثابت |
| `سيكوريتار_TAR_MAGIC_BYTES` | `securetar.TAR_MAGIC_BYTES` | ثابت |
| `سيكوريتار_TAR_MAGIC_وفسيت` | `securetar.TAR_MAGIC_OFFSET` | ثابت |
| `سيكوريتار_TYPE_تشيكينج` | `securetar.TYPE_CHECKING` | ثابت |
| `سيكوريتار_V3_KDF_ميمليميت` | `securetar.V3_KDF_MEMLIMIT` | ثابت |
| `سيكوريتار_V3_KDF_وبسليميت` | `securetar.V3_KDF_OPSLIMIT` | ثابت |
| `سيكوريتار_V3_تشاتشا20_هيدير_SIZE` | `securetar.V3_CHACHA20_HEADER_SIZE` | ثابت |
| `سيكوريتار_V3_ديريفيد_KEY_SALT_SIZE` | `securetar.V3_DERIVED_KEY_SALT_SIZE` | ثابت |
| `سيكوريتار_V3_ديريفيد_KEY_SIZE` | `securetar.V3_DERIVED_KEY_SIZE` | ثابت |
| `سيكوريتار_V3_سيكريتستريم_CHUNK_SIZE` | `securetar.V3_SECRETSTREAM_CHUNK_SIZE` | ثابت |
| `سيكوريتار_V3_سيكريتستريم_ابيتيس` | `securetar.V3_SECRETSTREAM_ABYTES` | ثابت |
| `سيكوريتار_ارجون2_SALT_SIZE` | `securetar.ARGON2_SALT_SIZE` | ثابت |
| `سيكوريتار_افتراضي_بوفسيز` | `securetar.DEFAULT_BUFSIZE` | ثابت |
| `سيكوريتار_افتراضي_سيفير_فيرسيون` | `securetar.DEFAULT_CIPHER_VERSION` | ثابت |
| `سيكوريتار_سيكوريتار_FILE_ID_فورمات` | `securetar.SECURETAR_FILE_ID_FORMAT` | ثابت |
| `سيكوريتار_سيكوريتار_FILE_ميتاداتا_فورمات` | `securetar.SECURETAR_FILE_METADATA_FORMAT` | ثابت |
| `سيكوريتار_سيكوريتار_MAGIC` | `securetar.SECURETAR_MAGIC` | ثابت |
| `سيكوريتار_سيكوريتار_MAGIC_ريسيرفيد` | `securetar.SECURETAR_MAGIC_RESERVED` | ثابت |
| `سيكوريتار_سيكوريتار_V2_سيفير_INIT_SIZE` | `securetar.SECURETAR_V2_CIPHER_INIT_SIZE` | ثابت |
| `سيكوريتار_سيكوريتار_V2_هيدير_SIZE` | `securetar.SECURETAR_V2_HEADER_SIZE` | ثابت |
| `سيكوريتار_سيكوريتار_V3_سيفير_INIT_SIZE` | `securetar.SECURETAR_V3_CIPHER_INIT_SIZE` | ثابت |
| `سيكوريتار_سيكوريتار_V3_سيفير_INIT_فورمات` | `securetar.SECURETAR_V3_CIPHER_INIT_FORMAT` | ثابت |
| `سيكوريتار_سيكوريتار_V3_هيدير_SIZE` | `securetar.SECURETAR_V3_HEADER_SIZE` | ثابت |
| `سيكوريتار_سيكوريتار_ليجاسي_هيدير_SIZE` | `securetar.SECURETAR_LEGACY_HEADER_SIZE` | ثابت |
