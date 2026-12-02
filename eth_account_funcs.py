"""مولّد تلقائياً — مكتبة eth_account لـ APL.

حسابات إيثيريوم.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eth_account، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ETH_ACCOUNT_FUNCS = {
    "إيث_أكاونت_أنواع_اكسيس_قائمة_ينتري": "eth_account.types.AccessListEntry",
    "إيث_أكاونت_أنواع_اوثوريزاتيون_قاموس": "eth_account.types.AuthorizationDict",
    "إيث_أكاونت_أنواع_سيجنيد_اوثوريزاتيون_قاموس": "eth_account.types.SignedAuthorizationDict",
    "إيث_أكاونت_أنواع_لانجواج": "eth_account.types.Language",
    "إيث_أكاونت_اكاونت_اكاونت": "eth_account.account.Account",
    "إيث_أكاونت_اكاونت_اكاونت_إنشاء": "eth_account.account.Account.create",
    "إيث_أكاونت_اكاونت_اكاونت_إنشاء_ويث_منيمونيك": "eth_account.account.Account.create_with_mnemonic",
    "إيث_أكاونت_اكاونت_اكاونت_ديكريبت": "eth_account.account.Account.decrypt",
    "إيث_أكاونت_اكاونت_اكاونت_ريكوفير_ترانساكتيون": "eth_account.account.Account.recover_transaction",
    "إيث_أكاونت_اكاونت_اكاونت_ريكوفير_ميساج": "eth_account.account.Account.recover_message",
    "إيث_أكاونت_اكاونت_اكاونت_سيجن_اوثوريزاتيون": "eth_account.account.Account.sign_authorization",
    "إيث_أكاونت_اكاونت_اكاونت_سيجن_ترانساكتيون": "eth_account.account.Account.sign_transaction",
    "إيث_أكاونت_اكاونت_اكاونت_سيجن_تيبيد_بيانات": "eth_account.account.Account.sign_typed_data",
    "إيث_أكاونت_اكاونت_اكاونت_سيجن_ميساج": "eth_account.account.Account.sign_message",
    "إيث_أكاونت_اكاونت_اكاونت_ضبط_مفتاح_باكيند": "eth_account.account.Account.set_key_backend",
    "إيث_أكاونت_اكاونت_اكاونت_فروم_مفتاح": "eth_account.account.Account.from_key",
    "إيث_أكاونت_اكاونت_اكاونت_فروم_منيمونيك": "eth_account.account.Account.from_mnemonic",
    "إيث_أكاونت_اكاونت_اكاونت_ونساف_سيجن_هاش": "eth_account.account.Account.unsafe_sign_hash",
    "إيث_أكاونت_اكاونت_اكاونت_ينابل_وناوديتيد_هدواليت_فيتوريس": "eth_account.account.Account.enable_unaudited_hdwallet_features",
    "إيث_أكاونت_اكاونت_اكاونت_ينكريبت": "eth_account.account.Account.encrypt",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس": "eth_account.account_local_actions.AccountLocalActions",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_اوثوريزاتيون": "eth_account.account_local_actions.AccountLocalActions.sign_authorization",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_ترانساكتيون": "eth_account.account_local_actions.AccountLocalActions.sign_transaction",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_تيبيد_بيانات": "eth_account.account_local_actions.AccountLocalActions.sign_typed_data",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_ميساج": "eth_account.account_local_actions.AccountLocalActions.sign_message",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_ونساف_سيجن_هاش": "eth_account.account_local_actions.AccountLocalActions.unsafe_sign_hash",
    "إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_ينكريبت": "eth_account.account_local_actions.AccountLocalActions.encrypt",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب": "eth_account.typed_transactions.base.Blob",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_KZG_كوميتمينت": "eth_account.typed_transactions.base.BlobKZGCommitment",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_KZG_كوميتمينت_فاليدات_كوميتمينت": "eth_account.typed_transactions.base.BlobKZGCommitment.validate_commitment",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بروف": "eth_account.typed_transactions.base.BlobProof",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بروف_فاليدات_بروف": "eth_account.typed_transactions.base.BlobProof.validate_proof",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات": "eth_account.typed_transactions.base.BlobPooledTransactionData",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات_فاليدات_بلوبس": "eth_account.typed_transactions.base.BlobPooledTransactionData.validate_blobs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات_موديل_بوست_ينيت": "eth_account.typed_transactions.base.BlobPooledTransactionData.model_post_init",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_سيل_بروف": "eth_account.typed_transactions.base.BlobCellProof",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_سيل_بروف_فاليدات_بروف": "eth_account.typed_transactions.base.BlobCellProof.validate_proof",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فاليدات_بيانات": "eth_account.typed_transactions.base.Blob.validate_data",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فيرسيونيد_هاش": "eth_account.typed_transactions.base.BlobVersionedHash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فيرسيونيد_هاش_فاليدات_فيرسيونيد_هاش": "eth_account.typed_transactions.base.BlobVersionedHash.validate_versioned_hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_اس_قاموس": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.as_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_اسيرت_فاليد_فيلدس": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.assert_valid_fields",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_بيلود": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.payload",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فرس": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.vrs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فروم_بايتات": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.from_bytes",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فروم_قاموس": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.from_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_هاش": "eth_account.typed_transactions.access_list_transaction.AccessListTransaction.hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_اس_قاموس": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.as_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_اسيرت_فاليد_فيلدس": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.assert_valid_fields",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_بيلود": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.payload",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فرس": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.vrs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فروم_بايتات": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.from_bytes",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فروم_قاموس": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.from_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_هاش": "eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون": "eth_account.typed_transactions.typed_transaction.TypedTransaction",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_اس_قاموس": "eth_account.typed_transactions.typed_transaction.TypedTransaction.as_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فرس": "eth_account.typed_transactions.typed_transaction.TypedTransaction.vrs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فروم_بايتات": "eth_account.typed_transactions.typed_transaction.TypedTransaction.from_bytes",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فروم_قاموس": "eth_account.typed_transactions.typed_transaction.TypedTransaction.from_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_هاش": "eth_account.typed_transactions.typed_transaction.TypedTransaction.hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_ينكود": "eth_account.typed_transactions.typed_transaction.TypedTransaction.encode",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_اس_قاموس": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.as_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_اسيرت_فاليد_فيلدس": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.assert_valid_fields",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_بيلود": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.payload",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فرس": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.vrs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فروم_بايتات": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.from_bytes",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فروم_قاموس": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.from_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_هاش": "eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_اوثوريزاتيون": "eth_account.typed_transactions.set_code_transaction.Authorization",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_اوثوريزاتيون_هاش": "eth_account.typed_transactions.set_code_transaction.Authorization.hash",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_سيجنيد_اوثوريزاتيون": "eth_account.typed_transactions.set_code_transaction.SignedAuthorization",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_اس_قاموس": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.as_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_اسيرت_فاليد_فيلدس": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.assert_valid_fields",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_بيلود": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.payload",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فرس": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.vrs",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فروم_بايتات": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.from_bytes",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فروم_قاموس": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.from_dict",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_هاش": "eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.hash",
    "إيث_أكاونت_داتاستروكتوريس_سيجنيد_ترانساكتيون": "eth_account.datastructures.SignedTransaction",
    "إيث_أكاونت_داتاستروكتوريس_سيجنيد_ضبط_كود_اوثوريزاتيون": "eth_account.datastructures.SignedSetCodeAuthorization",
    "إيث_أكاونت_داتاستروكتوريس_سيجنيد_ضبط_كود_اوثوريزاتيون_سيرياليز_ادريس": "eth_account.datastructures.SignedSetCodeAuthorization.serialize_address",
    "إيث_أكاونت_داتاستروكتوريس_سيجنيد_ميساج": "eth_account.datastructures.SignedMessage",
    "إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت": "eth_account.signers.base.BaseAccount",
    "إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_سيجن_ترانساكتيون": "eth_account.signers.base.BaseAccount.sign_transaction",
    "إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_سيجن_ميساج": "eth_account.signers.base.BaseAccount.sign_message",
    "إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_ونساف_سيجن_هاش": "eth_account.signers.base.BaseAccount.unsafe_sign_hash",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت": "eth_account.signers.local.LocalAccount",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_اوثوريزاتيون": "eth_account.signers.local.LocalAccount.sign_authorization",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_ترانساكتيون": "eth_account.signers.local.LocalAccount.sign_transaction",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_تيبيد_بيانات": "eth_account.signers.local.LocalAccount.sign_typed_data",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_ميساج": "eth_account.signers.local.LocalAccount.sign_message",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_ونساف_سيجن_هاش": "eth_account.signers.local.LocalAccount.unsafe_sign_hash",
    "إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_ينكريبت": "eth_account.signers.local.LocalAccount.encrypt",
    "إيث_أكاونت_ميساجيس_ديفونكت_هاش_ميساج": "eth_account.messages.defunct_hash_message",
    "إيث_أكاونت_ميساجيس_سيجنابل_ميساج": "eth_account.messages.SignableMessage",
    "إيث_أكاونت_ميساجيس_ينكود_تيبيد_بيانات": "eth_account.messages.encode_typed_data",
    "إيث_أكاونت_ميساجيس_ينكود_ديفونكت": "eth_account.messages.encode_defunct",
    "إيث_أكاونت_ميساجيس_ينكود_ينتينديد_فاليداتور": "eth_account.messages.encode_intended_validator",
    "إيث_أكاونت_هداكاونت_جينيرات_منيمونيك": "eth_account.hdaccount.generate_mnemonic",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار": "eth_account.hdaccount.deterministic.HDPath",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار_ديريف": "eth_account.hdaccount.deterministic.HDPath.derive",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار_ينكود": "eth_account.hdaccount.deterministic.HDPath.encode",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_ديريف_تشيلد_مفتاح": "eth_account.hdaccount.deterministic.derive_child_key",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود": "eth_account.hdaccount.deterministic.SoftNode",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود": "eth_account.hdaccount.deterministic.Node",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_ديكود": "eth_account.hdaccount.deterministic.Node.decode",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_سيرياليز": "eth_account.hdaccount.deterministic.Node.serialize",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_ينكود": "eth_account.hdaccount.deterministic.Node.encode",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود": "eth_account.hdaccount.deterministic.HardNode",
    "إيث_أكاونت_هداكاونت_سيد_فروم_منيمونيك": "eth_account.hdaccount.seed_from_mnemonic",
    "إيث_أكاونت_هداكاونت_مفتاح_فروم_سيد": "eth_account.hdaccount.key_from_seed",
    "إيث_أكاونت_هداكاونت_منيمونيك_جلب_وردليست": "eth_account.hdaccount.mnemonic.get_wordlist",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك": "eth_account.hdaccount.mnemonic.Mnemonic",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_إلى_سيد": "eth_account.hdaccount.mnemonic.Mnemonic.to_seed",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_إلى_منيمونيك": "eth_account.hdaccount.mnemonic.Mnemonic.to_mnemonic",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_جينيرات": "eth_account.hdaccount.mnemonic.Mnemonic.generate",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_ديتيكت_لانجواج": "eth_account.hdaccount.mnemonic.Mnemonic.detect_language",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_قائمة_لانجواجيس": "eth_account.hdaccount.mnemonic.Mnemonic.list_languages",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_قائمة_لانجواجيس_ينوم": "eth_account.hdaccount.mnemonic.Mnemonic.list_languages_enum",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يس_منيمونيك_فاليد": "eth_account.hdaccount.mnemonic.Mnemonic.is_mnemonic_valid",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يكسباند": "eth_account.hdaccount.mnemonic.Mnemonic.expand",
    "إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يكسباند_كلمة": "eth_account.hdaccount.mnemonic.Mnemonic.expand_word",
}

ETH_ACCOUNT_CONSTS = {
    "إيث_أكاونت_اكاونت_يثيريوم_افتراضي_PATH": "eth_account.account.ETHEREUM_DEFAULT_PATH",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_تروستيد_SETUP": "eth_account.typed_transactions.base.TRUSTED_SETUP",
    "إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_فيرسيونيد_HASH_فيرسيون_KZG": "eth_account.typed_transactions.base.VERSIONED_HASH_VERSION_KZG",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود_TAG": "eth_account.hdaccount.deterministic.SoftNode.TAG",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود_وفسيت": "eth_account.hdaccount.deterministic.SoftNode.OFFSET",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سيكب256ك1_N": "eth_account.hdaccount.deterministic.SECP256K1_N",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_TAG": "eth_account.hdaccount.deterministic.Node.TAG",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_وفسيت": "eth_account.hdaccount.deterministic.Node.OFFSET",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود_TAG": "eth_account.hdaccount.deterministic.HardNode.TAG",
    "إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود_وفسيت": "eth_account.hdaccount.deterministic.HardNode.OFFSET",
    "إيث_أكاونت_هداكاونت_منيمونيك_وردليست_LEN": "eth_account.hdaccount.mnemonic.WORDLIST_LEN",
    "إيث_أكاونت_هداكاونت_يثيريوم_افتراضي_PATH": "eth_account.hdaccount.ETHEREUM_DEFAULT_PATH",
}

IMPORT_MODULES = ['eth_account', 'eth_account.account', 'eth_account.account_local_actions', 'eth_account.datastructures', 'eth_account.hdaccount', 'eth_account.hdaccount.deterministic', 'eth_account.hdaccount.mnemonic', 'eth_account.messages', 'eth_account.signers.base', 'eth_account.signers.local', 'eth_account.typed_transactions.access_list_transaction', 'eth_account.typed_transactions.base', 'eth_account.typed_transactions.blob_transactions.blob_transaction', 'eth_account.typed_transactions.dynamic_fee_transaction', 'eth_account.typed_transactions.set_code_transaction', 'eth_account.typed_transactions.typed_transaction', 'eth_account.types']
IMPORT_CHECK = r"(?<![\w.])(?:eth_account)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ETH_ACCOUNT_HELP = [
    "# eth_account - حسابات إيثيريوم",
]

_ETH_ACCOUNT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eth_account_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ETH_ACCOUNT_CONSTS:
        return ETH_ACCOUNT_CONSTS[word]
    if word in ETH_ACCOUNT_FUNCS:
        return ETH_ACCOUNT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ETH_ACCOUNT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ETH_ACCOUNT_TOKEN.sub(_eth_account_replace, text)
