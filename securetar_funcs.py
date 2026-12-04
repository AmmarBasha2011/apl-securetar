"""مولّد تلقائياً — مكتبة securetar لـ APL.

مكتبة securetar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية securetar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SECURETAR_FUNCS = {
    "سيكوريتار_أضف_ملف_خطأ": "securetar.AddFileError",
    "سيكوريتار_اتوميك_كونتينتس_أضف": "securetar.atomic_contents_add",
    "سيكوريتار_ايس_كبك_تدفق_فاكتوري": "securetar.AesCbcStreamFactory",
    "سيكوريتار_جلب_ارتشيف_أقصى_سيفيرتيكست_حجم": "securetar.get_archive_max_ciphertext_size",
    "سيكوريتار_ديكريبت_ريدير": "securetar.DecryptReader",
    "سيكوريتار_سيفير_تدفق": "securetar.CipherStream",
    "سيكوريتار_سيفير_تدفق_أغلق": "securetar.CipherStream.close",
    "سيكوريتار_سيفير_تدفق_فاكتوري": "securetar.CipherStreamFactory",
    "سيكوريتار_سيفير_ريدير": "securetar.CipherReader",
    "سيكوريتار_سيفير_ريدير_اقرأ": "securetar.CipherReader.read",
    "سيكوريتار_سيفير_نمط": "securetar.CipherMode",
    "سيكوريتار_سيكريت_تدفق_فاكتوري": "securetar.SecretStreamFactory",
    "سيكوريتار_سيكور_تار_ارتشيف": "securetar.SecureTarArchive",
    "سيكوريتار_سيكور_تار_ارتشيف_أغلق": "securetar.SecureTarArchive.close",
    "سيكوريتار_سيكور_تار_ارتشيف_إنشاء_تار": "securetar.SecureTarArchive.create_tar",
    "سيكوريتار_سيكور_تار_ارتشيف_افتح": "securetar.SecureTarArchive.open",
    "سيكوريتار_سيكور_تار_ارتشيف_فاليدات": "securetar.SecureTarArchive.validate",
    "سيكوريتار_سيكور_تار_ارتشيف_فاليدات_باسورد": "securetar.SecureTarArchive.validate_password",
    "سيكوريتار_سيكور_تار_ارتشيف_يكستراكت_تار": "securetar.SecureTarArchive.extract_tar",
    "سيكوريتار_سيكور_تار_ارتشيف_يمبورت_تار": "securetar.SecureTarArchive.import_tar",
    "سيكوريتار_سيكور_تار_اقرأ_خطأ": "securetar.SecureTarReadError",
    "سيكوريتار_سيكور_تار_خطأ": "securetar.SecureTarError",
    "سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال": "securetar.SecureTarDerivedKeyMaterial",
    "سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال_V_2": "securetar.SecureTarDerivedKeyMaterialV2",
    "سيكوريتار_سيكور_تار_ديريفيد_مفتاح_ماتيريال_V_3": "securetar.SecureTarDerivedKeyMaterialV3",
    "سيكوريتار_سيكور_تار_ديكريبت_تدفق": "securetar.SecureTarDecryptStream",
    "سيكوريتار_سيكور_تار_ديكريبت_تدفق_فاليدات": "securetar.SecureTarDecryptStream.validate",
    "سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست": "securetar.SecureTarRootKeyContext",
    "سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست_ديريف_مفتاح_ماتيريال": "securetar.SecureTarRootKeyContext.derive_key_material",
    "سيكوريتار_سيكور_تار_روت_مفتاح_كونتيكست_ريستور_مفتاح_ماتيريال": "securetar.SecureTarRootKeyContext.restore_key_material",
    "سيكوريتار_سيكور_تار_ملف": "securetar.SecureTarFile",
    "سيكوريتار_سيكور_تار_ملف_أغلق": "securetar.SecureTarFile.close",
    "سيكوريتار_سيكور_تار_ملف_افتح": "securetar.SecureTarFile.open",
    "سيكوريتار_سيكور_تار_ملف_فاليدات": "securetar.SecureTarFile.validate",
    "سيكوريتار_سيكور_تار_ملف_فاليدات_باسورد": "securetar.SecureTarFile.validate_password",
    "سيكوريتار_سيكور_تار_هيدير": "securetar.SecureTarHeader",
    "سيكوريتار_سيكور_تار_هيدير_إلى_بايتات": "securetar.SecureTarHeader.to_bytes",
    "سيكوريتار_سيكور_تار_هيدير_فروم_بايتات": "securetar.SecureTarHeader.from_bytes",
    "سيكوريتار_سيكور_تار_ينكريبت_تدفق": "securetar.SecureTarEncryptStream",
    "سيكوريتار_مفتاح_ديريفاتيون_V_2": "securetar.KeyDerivationV2",
    "سيكوريتار_مفتاح_ديريفاتيون_V_2_جلب_مفتاح_ماتيريال": "securetar.KeyDerivationV2.get_key_material",
    "سيكوريتار_مفتاح_ديريفاتيون_V_3": "securetar.KeyDerivationV3",
    "سيكوريتار_مفتاح_ديريفاتيون_V_3_إنشاء": "securetar.KeyDerivationV3.create",
    "سيكوريتار_مفتاح_ديريفاتيون_V_3_جلب_مفتاح_ماتيريال": "securetar.KeyDerivationV3.get_key_material",
    "سيكوريتار_مفتاح_ديريفاتيون_V_3_فروم_هيدير": "securetar.KeyDerivationV3.from_header",
    "سيكوريتار_مفتاح_ديريفاتيون_ستراتيجي": "securetar.KeyDerivationStrategy",
    "سيكوريتار_مفتاح_ديريفاتيون_ستراتيجي_جلب_مفتاح_ماتيريال": "securetar.KeyDerivationStrategy.get_key_material",
    "سيكوريتار_ينفاليد_باسورد_خطأ": "securetar.InvalidPasswordError",
    "سيكوريتار_ينكريبت_ريدير": "securetar.EncryptReader",
    "سيكوريتار_ينكريبت_وريتير": "securetar.EncryptWriter",
    "سيكوريتار_ينكريبت_وريتير_اكتب": "securetar.EncryptWriter.write",
    "سيكوريتار_ينير_سيكور_تار_ملف": "securetar.InnerSecureTarFile",
}

SECURETAR_CONSTS = {
    "سيكوريتار_AES_BLOCK_SIZE": "securetar.AES_BLOCK_SIZE",
    "سيكوريتار_AES_BLOCK_SIZE_BITS": "securetar.AES_BLOCK_SIZE_BITS",
    "سيكوريتار_AES_IV_SIZE": "securetar.AES_IV_SIZE",
    "سيكوريتار_GZIP_MAGIC_BYTES": "securetar.GZIP_MAGIC_BYTES",
    "سيكوريتار_MOD_READ": "securetar.MOD_READ",
    "سيكوريتار_MOD_WRITE": "securetar.MOD_WRITE",
    "سيكوريتار_MOD_يكسكلوسيف": "securetar.MOD_EXCLUSIVE",
    "سيكوريتار_NSS_TAG_FINAL": "securetar.NSS_TAG_FINAL",
    "سيكوريتار_NSS_TAG_ميساج": "securetar.NSS_TAG_MESSAGE",
    "سيكوريتار_TAR_BLOCK_SIZE": "securetar.TAR_BLOCK_SIZE",
    "سيكوريتار_TAR_MAGIC_BYTES": "securetar.TAR_MAGIC_BYTES",
    "سيكوريتار_TAR_MAGIC_وفسيت": "securetar.TAR_MAGIC_OFFSET",
    "سيكوريتار_TYPE_تشيكينج": "securetar.TYPE_CHECKING",
    "سيكوريتار_V3_KDF_ميمليميت": "securetar.V3_KDF_MEMLIMIT",
    "سيكوريتار_V3_KDF_وبسليميت": "securetar.V3_KDF_OPSLIMIT",
    "سيكوريتار_V3_تشاتشا20_هيدير_SIZE": "securetar.V3_CHACHA20_HEADER_SIZE",
    "سيكوريتار_V3_ديريفيد_KEY_SALT_SIZE": "securetar.V3_DERIVED_KEY_SALT_SIZE",
    "سيكوريتار_V3_ديريفيد_KEY_SIZE": "securetar.V3_DERIVED_KEY_SIZE",
    "سيكوريتار_V3_سيكريتستريم_CHUNK_SIZE": "securetar.V3_SECRETSTREAM_CHUNK_SIZE",
    "سيكوريتار_V3_سيكريتستريم_ابيتيس": "securetar.V3_SECRETSTREAM_ABYTES",
    "سيكوريتار_ارجون2_SALT_SIZE": "securetar.ARGON2_SALT_SIZE",
    "سيكوريتار_افتراضي_بوفسيز": "securetar.DEFAULT_BUFSIZE",
    "سيكوريتار_افتراضي_سيفير_فيرسيون": "securetar.DEFAULT_CIPHER_VERSION",
    "سيكوريتار_سيكوريتار_FILE_ID_فورمات": "securetar.SECURETAR_FILE_ID_FORMAT",
    "سيكوريتار_سيكوريتار_FILE_ميتاداتا_فورمات": "securetar.SECURETAR_FILE_METADATA_FORMAT",
    "سيكوريتار_سيكوريتار_MAGIC": "securetar.SECURETAR_MAGIC",
    "سيكوريتار_سيكوريتار_MAGIC_ريسيرفيد": "securetar.SECURETAR_MAGIC_RESERVED",
    "سيكوريتار_سيكوريتار_V2_سيفير_INIT_SIZE": "securetar.SECURETAR_V2_CIPHER_INIT_SIZE",
    "سيكوريتار_سيكوريتار_V2_هيدير_SIZE": "securetar.SECURETAR_V2_HEADER_SIZE",
    "سيكوريتار_سيكوريتار_V3_سيفير_INIT_SIZE": "securetar.SECURETAR_V3_CIPHER_INIT_SIZE",
    "سيكوريتار_سيكوريتار_V3_سيفير_INIT_فورمات": "securetar.SECURETAR_V3_CIPHER_INIT_FORMAT",
    "سيكوريتار_سيكوريتار_V3_هيدير_SIZE": "securetar.SECURETAR_V3_HEADER_SIZE",
    "سيكوريتار_سيكوريتار_ليجاسي_هيدير_SIZE": "securetar.SECURETAR_LEGACY_HEADER_SIZE",
}

IMPORT_MODULES = ['securetar']
IMPORT_CHECK = r"(?<![\w.])(?:securetar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SECURETAR_HELP = [
    "# securetar - مكتبة securetar للغة APL",
]

_SECURETAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _securetar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SECURETAR_CONSTS:
        return SECURETAR_CONSTS[word]
    if word in SECURETAR_FUNCS:
        return SECURETAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SECURETAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SECURETAR_TOKEN.sub(_securetar_replace, text)
