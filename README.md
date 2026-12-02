# مكتبة eth_account للغة APL

حسابات إيثيريوم. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eth_account`.

## التثبيت

```
عمار مكتبة تحميل eth_account
```

أو من داخل مشروعك:

```apl
استورد eth_account
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `eth_account`، فلازم تكون متسطبة:

```
pip install eth-account
```

## الكلمات اللي بتضيفها

**138 عنصراً عربياً** (الدوال: 126، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إيث_أكاونت_أنواع_اكسيس_قائمة_ينتري` | `eth_account.types.AccessListEntry` | دالة |
| `إيث_أكاونت_أنواع_اوثوريزاتيون_قاموس` | `eth_account.types.AuthorizationDict` | دالة |
| `إيث_أكاونت_أنواع_سيجنيد_اوثوريزاتيون_قاموس` | `eth_account.types.SignedAuthorizationDict` | دالة |
| `إيث_أكاونت_أنواع_لانجواج` | `eth_account.types.Language` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت` | `eth_account.account.Account` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_إنشاء` | `eth_account.account.Account.create` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_إنشاء_ويث_منيمونيك` | `eth_account.account.Account.create_with_mnemonic` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ديكريبت` | `eth_account.account.Account.decrypt` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ريكوفير_ترانساكتيون` | `eth_account.account.Account.recover_transaction` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ريكوفير_ميساج` | `eth_account.account.Account.recover_message` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_سيجن_اوثوريزاتيون` | `eth_account.account.Account.sign_authorization` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_سيجن_ترانساكتيون` | `eth_account.account.Account.sign_transaction` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_سيجن_تيبيد_بيانات` | `eth_account.account.Account.sign_typed_data` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_سيجن_ميساج` | `eth_account.account.Account.sign_message` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ضبط_مفتاح_باكيند` | `eth_account.account.Account.set_key_backend` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_فروم_مفتاح` | `eth_account.account.Account.from_key` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_فروم_منيمونيك` | `eth_account.account.Account.from_mnemonic` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ونساف_سيجن_هاش` | `eth_account.account.Account.unsafe_sign_hash` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ينابل_وناوديتيد_هدواليت_فيتوريس` | `eth_account.account.Account.enable_unaudited_hdwallet_features` | دالة |
| `إيث_أكاونت_اكاونت_اكاونت_ينكريبت` | `eth_account.account.Account.encrypt` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس` | `eth_account.account_local_actions.AccountLocalActions` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_اوثوريزاتيون` | `eth_account.account_local_actions.AccountLocalActions.sign_authorization` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_ترانساكتيون` | `eth_account.account_local_actions.AccountLocalActions.sign_transaction` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_تيبيد_بيانات` | `eth_account.account_local_actions.AccountLocalActions.sign_typed_data` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_سيجن_ميساج` | `eth_account.account_local_actions.AccountLocalActions.sign_message` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_ونساف_سيجن_هاش` | `eth_account.account_local_actions.AccountLocalActions.unsafe_sign_hash` | دالة |
| `إيث_أكاونت_اكاونت_لوكال_اكتيونس_اكاونت_لوكال_اكتيونس_ينكريبت` | `eth_account.account_local_actions.AccountLocalActions.encrypt` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب` | `eth_account.typed_transactions.base.Blob` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_KZG_كوميتمينت` | `eth_account.typed_transactions.base.BlobKZGCommitment` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_KZG_كوميتمينت_فاليدات_كوميتمينت` | `eth_account.typed_transactions.base.BlobKZGCommitment.validate_commitment` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بروف` | `eth_account.typed_transactions.base.BlobProof` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بروف_فاليدات_بروف` | `eth_account.typed_transactions.base.BlobProof.validate_proof` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات` | `eth_account.typed_transactions.base.BlobPooledTransactionData` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات_فاليدات_بلوبس` | `eth_account.typed_transactions.base.BlobPooledTransactionData.validate_blobs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_بوليد_ترانساكتيون_بيانات_موديل_بوست_ينيت` | `eth_account.typed_transactions.base.BlobPooledTransactionData.model_post_init` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_سيل_بروف` | `eth_account.typed_transactions.base.BlobCellProof` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_سيل_بروف_فاليدات_بروف` | `eth_account.typed_transactions.base.BlobCellProof.validate_proof` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فاليدات_بيانات` | `eth_account.typed_transactions.base.Blob.validate_data` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فيرسيونيد_هاش` | `eth_account.typed_transactions.base.BlobVersionedHash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_بلوب_فيرسيونيد_هاش_فاليدات_فيرسيونيد_هاش` | `eth_account.typed_transactions.base.BlobVersionedHash.validate_versioned_hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_اس_قاموس` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.as_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_اسيرت_فاليد_فيلدس` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.assert_valid_fields` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_بيلود` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.payload` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فرس` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.vrs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فروم_بايتات` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.from_bytes` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_فروم_قاموس` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.from_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_اكسيس_قائمة_ترانساكتيون_اكسيس_قائمة_ترانساكتيون_هاش` | `eth_account.typed_transactions.access_list_transaction.AccessListTransaction.hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_اس_قاموس` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.as_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_اسيرت_فاليد_فيلدس` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.assert_valid_fields` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_بيلود` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.payload` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فرس` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.vrs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فروم_بايتات` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.from_bytes` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_فروم_قاموس` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.from_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_بلوب_ترانساكتيونس_بلوب_ترانساكتيون_بلوب_ترانساكتيون_هاش` | `eth_account.typed_transactions.blob_transactions.blob_transaction.BlobTransaction.hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون` | `eth_account.typed_transactions.typed_transaction.TypedTransaction` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_اس_قاموس` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.as_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فرس` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.vrs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فروم_بايتات` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.from_bytes` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_فروم_قاموس` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.from_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_هاش` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_تيبيد_ترانساكتيون_تيبيد_ترانساكتيون_ينكود` | `eth_account.typed_transactions.typed_transaction.TypedTransaction.encode` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_اس_قاموس` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.as_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_اسيرت_فاليد_فيلدس` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.assert_valid_fields` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_بيلود` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.payload` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فرس` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.vrs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فروم_بايتات` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.from_bytes` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_فروم_قاموس` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.from_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ديناميك_في_ترانساكتيون_ديناميك_في_ترانساكتيون_هاش` | `eth_account.typed_transactions.dynamic_fee_transaction.DynamicFeeTransaction.hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_اوثوريزاتيون` | `eth_account.typed_transactions.set_code_transaction.Authorization` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_اوثوريزاتيون_هاش` | `eth_account.typed_transactions.set_code_transaction.Authorization.hash` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_سيجنيد_اوثوريزاتيون` | `eth_account.typed_transactions.set_code_transaction.SignedAuthorization` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_اس_قاموس` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.as_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_اسيرت_فاليد_فيلدس` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.assert_valid_fields` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_بيلود` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.payload` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فرس` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.vrs` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فروم_بايتات` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.from_bytes` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_فروم_قاموس` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.from_dict` | دالة |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_ضبط_كود_ترانساكتيون_ضبط_كود_ترانساكتيون_هاش` | `eth_account.typed_transactions.set_code_transaction.SetCodeTransaction.hash` | دالة |
| `إيث_أكاونت_داتاستروكتوريس_سيجنيد_ترانساكتيون` | `eth_account.datastructures.SignedTransaction` | دالة |
| `إيث_أكاونت_داتاستروكتوريس_سيجنيد_ضبط_كود_اوثوريزاتيون` | `eth_account.datastructures.SignedSetCodeAuthorization` | دالة |
| `إيث_أكاونت_داتاستروكتوريس_سيجنيد_ضبط_كود_اوثوريزاتيون_سيرياليز_ادريس` | `eth_account.datastructures.SignedSetCodeAuthorization.serialize_address` | دالة |
| `إيث_أكاونت_داتاستروكتوريس_سيجنيد_ميساج` | `eth_account.datastructures.SignedMessage` | دالة |
| `إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت` | `eth_account.signers.base.BaseAccount` | دالة |
| `إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_سيجن_ترانساكتيون` | `eth_account.signers.base.BaseAccount.sign_transaction` | دالة |
| `إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_سيجن_ميساج` | `eth_account.signers.base.BaseAccount.sign_message` | دالة |
| `إيث_أكاونت_سيجنيرس_أساس_أساس_اكاونت_ونساف_سيجن_هاش` | `eth_account.signers.base.BaseAccount.unsafe_sign_hash` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت` | `eth_account.signers.local.LocalAccount` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_اوثوريزاتيون` | `eth_account.signers.local.LocalAccount.sign_authorization` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_ترانساكتيون` | `eth_account.signers.local.LocalAccount.sign_transaction` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_تيبيد_بيانات` | `eth_account.signers.local.LocalAccount.sign_typed_data` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_سيجن_ميساج` | `eth_account.signers.local.LocalAccount.sign_message` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_ونساف_سيجن_هاش` | `eth_account.signers.local.LocalAccount.unsafe_sign_hash` | دالة |
| `إيث_أكاونت_سيجنيرس_لوكال_لوكال_اكاونت_ينكريبت` | `eth_account.signers.local.LocalAccount.encrypt` | دالة |
| `إيث_أكاونت_ميساجيس_ديفونكت_هاش_ميساج` | `eth_account.messages.defunct_hash_message` | دالة |
| `إيث_أكاونت_ميساجيس_سيجنابل_ميساج` | `eth_account.messages.SignableMessage` | دالة |
| `إيث_أكاونت_ميساجيس_ينكود_تيبيد_بيانات` | `eth_account.messages.encode_typed_data` | دالة |
| `إيث_أكاونت_ميساجيس_ينكود_ديفونكت` | `eth_account.messages.encode_defunct` | دالة |
| `إيث_أكاونت_ميساجيس_ينكود_ينتينديد_فاليداتور` | `eth_account.messages.encode_intended_validator` | دالة |
| `إيث_أكاونت_هداكاونت_جينيرات_منيمونيك` | `eth_account.hdaccount.generate_mnemonic` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار` | `eth_account.hdaccount.deterministic.HDPath` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار_ديريف` | `eth_account.hdaccount.deterministic.HDPath.derive` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_HD_مسار_ينكود` | `eth_account.hdaccount.deterministic.HDPath.encode` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_ديريف_تشيلد_مفتاح` | `eth_account.hdaccount.deterministic.derive_child_key` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود` | `eth_account.hdaccount.deterministic.SoftNode` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود` | `eth_account.hdaccount.deterministic.Node` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_ديكود` | `eth_account.hdaccount.deterministic.Node.decode` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_سيرياليز` | `eth_account.hdaccount.deterministic.Node.serialize` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_ينكود` | `eth_account.hdaccount.deterministic.Node.encode` | دالة |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود` | `eth_account.hdaccount.deterministic.HardNode` | دالة |
| `إيث_أكاونت_هداكاونت_سيد_فروم_منيمونيك` | `eth_account.hdaccount.seed_from_mnemonic` | دالة |
| `إيث_أكاونت_هداكاونت_مفتاح_فروم_سيد` | `eth_account.hdaccount.key_from_seed` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_جلب_وردليست` | `eth_account.hdaccount.mnemonic.get_wordlist` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك` | `eth_account.hdaccount.mnemonic.Mnemonic` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_إلى_سيد` | `eth_account.hdaccount.mnemonic.Mnemonic.to_seed` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_إلى_منيمونيك` | `eth_account.hdaccount.mnemonic.Mnemonic.to_mnemonic` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_جينيرات` | `eth_account.hdaccount.mnemonic.Mnemonic.generate` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_ديتيكت_لانجواج` | `eth_account.hdaccount.mnemonic.Mnemonic.detect_language` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_قائمة_لانجواجيس` | `eth_account.hdaccount.mnemonic.Mnemonic.list_languages` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_قائمة_لانجواجيس_ينوم` | `eth_account.hdaccount.mnemonic.Mnemonic.list_languages_enum` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يس_منيمونيك_فاليد` | `eth_account.hdaccount.mnemonic.Mnemonic.is_mnemonic_valid` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يكسباند` | `eth_account.hdaccount.mnemonic.Mnemonic.expand` | دالة |
| `إيث_أكاونت_هداكاونت_منيمونيك_منيمونيك_يكسباند_كلمة` | `eth_account.hdaccount.mnemonic.Mnemonic.expand_word` | دالة |
| `إيث_أكاونت_اكاونت_يثيريوم_افتراضي_PATH` | `eth_account.account.ETHEREUM_DEFAULT_PATH` | ثابت |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_تروستيد_SETUP` | `eth_account.typed_transactions.base.TRUSTED_SETUP` | ثابت |
| `إيث_أكاونت_تيبيد_ترانساكتيونس_أساس_فيرسيونيد_HASH_فيرسيون_KZG` | `eth_account.typed_transactions.base.VERSIONED_HASH_VERSION_KZG` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود_TAG` | `eth_account.hdaccount.deterministic.SoftNode.TAG` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سوفت_نود_وفسيت` | `eth_account.hdaccount.deterministic.SoftNode.OFFSET` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_سيكب256ك1_N` | `eth_account.hdaccount.deterministic.SECP256K1_N` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_TAG` | `eth_account.hdaccount.deterministic.Node.TAG` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_نود_وفسيت` | `eth_account.hdaccount.deterministic.Node.OFFSET` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود_TAG` | `eth_account.hdaccount.deterministic.HardNode.TAG` | ثابت |
| `إيث_أكاونت_هداكاونت_ديتيرمينيستيك_هارد_نود_وفسيت` | `eth_account.hdaccount.deterministic.HardNode.OFFSET` | ثابت |
| `إيث_أكاونت_هداكاونت_منيمونيك_وردليست_LEN` | `eth_account.hdaccount.mnemonic.WORDLIST_LEN` | ثابت |
| `إيث_أكاونت_هداكاونت_يثيريوم_افتراضي_PATH` | `eth_account.hdaccount.ETHEREUM_DEFAULT_PATH` | ثابت |
