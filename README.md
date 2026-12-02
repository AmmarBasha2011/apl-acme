# مكتبة acme للغة APL

بروتوكول ACME. كلمات عربية للغة APL تلف حزمة Python الحقيقية `acme`.

## التثبيت

```
عمار مكتبة تحميل acme
```

أو من داخل مشروعك:

```apl
استورد acme
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `acme`، فلازم تكون متسطبة:

```
pip install acme
```

## الكلمات اللي بتضيفها

**147 عنصراً عربياً** (الدوال: 136، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أكمي_تشالينجيس_DNS` | `acme.challenges.DNS` | دالة |
| `أكمي_تشالينجيس_DNS01` | `acme.challenges.DNS01` | دالة |
| `أكمي_تشالينجيس_DNS01_فاليداتيون` | `acme.challenges.DNS01.validation` | دالة |
| `أكمي_تشالينجيس_DNS01_فاليداتيون_دومين_اسم` | `acme.challenges.DNS01.validation_domain_name` | دالة |
| `أكمي_تشالينجيس_DNS_01_ريسبونس` | `acme.challenges.DNS01Response` | دالة |
| `أكمي_تشالينجيس_DNS_01_ريسبونس_سيمبل_فيريفي` | `acme.challenges.DNS01Response.simple_verify` | دالة |
| `أكمي_تشالينجيس_DNS_تشيك_فاليداتيون` | `acme.challenges.DNS.check_validation` | دالة |
| `أكمي_تشالينجيس_DNS_جين_ريسبونس` | `acme.challenges.DNS.gen_response` | دالة |
| `أكمي_تشالينجيس_DNS_جين_فاليداتيون` | `acme.challenges.DNS.gen_validation` | دالة |
| `أكمي_تشالينجيس_DNS_ريسبونس` | `acme.challenges.DNSResponse` | دالة |
| `أكمي_تشالينجيس_DNS_ريسبونس_تشيك_فاليداتيون` | `acme.challenges.DNSResponse.check_validation` | دالة |
| `أكمي_تشالينجيس_DNS_فاليداتيون_دومين_اسم` | `acme.challenges.DNS.validation_domain_name` | دالة |
| `أكمي_تشالينجيس_HTTP_01_ريسبونس` | `acme.challenges.HTTP01Response` | دالة |
| `أكمي_تشالينجيس_HTTP_01_ريسبونس_سيمبل_فيريفي` | `acme.challenges.HTTP01Response.simple_verify` | دالة |
| `أكمي_تشالينجيس_تشالينج` | `acme.challenges.Challenge` | دالة |
| `أكمي_تشالينجيس_تشالينج_ريسبونس` | `acme.challenges.ChallengeResponse` | دالة |
| `أكمي_تشالينجيس_تشالينج_ريسبونس_إلى_بارتيال_جسون` | `acme.challenges.ChallengeResponse.to_partial_json` | دالة |
| `أكمي_تشالينجيس_تشالينج_فروم_جسون` | `acme.challenges.Challenge.from_json` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج` | `acme.challenges.KeyAuthorizationChallenge` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس` | `acme.challenges.KeyAuthorizationChallenge.response` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_2` | `acme.challenges.KeyAuthorizationChallengeResponse` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_إلى_بارتيال_جسون` | `acme.challenges.KeyAuthorizationChallengeResponse.to_partial_json` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_اند_فاليداتيون` | `acme.challenges.KeyAuthorizationChallenge.response_and_validation` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_فيريفي` | `acme.challenges.KeyAuthorizationChallengeResponse.verify` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_فاليداتيون` | `acme.challenges.KeyAuthorizationChallenge.validation` | دالة |
| `أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_مفتاح_اوثوريزاتيون` | `acme.challenges.KeyAuthorizationChallenge.key_authorization` | دالة |
| `أكمي_تشالينجيس_هتب01` | `acme.challenges.HTTP01` | دالة |
| `أكمي_تشالينجيس_هتب01_فاليداتيون` | `acme.challenges.HTTP01.validation` | دالة |
| `أكمي_تشالينجيس_هتب01_وري` | `acme.challenges.HTTP01.uri` | دالة |
| `أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج` | `acme.challenges.UnrecognizedChallenge` | دالة |
| `أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج_إلى_بارتيال_جسون` | `acme.challenges.UnrecognizedChallenge.to_partial_json` | دالة |
| `أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج_فروم_جسون` | `acme.challenges.UnrecognizedChallenge.from_json` | دالة |
| `أكمي_جوس_JWS` | `acme.jws.JWS` | دالة |
| `أكمي_جوس_JWS_سيجن` | `acme.jws.JWS.sign` | دالة |
| `أكمي_جوس_سيجناتور` | `acme.jws.Signature` | دالة |
| `أكمي_جوس_هيدير` | `acme.jws.Header` | دالة |
| `أكمي_ستاندالون_ACME_سيرفير_ميكسين` | `acme.standalone.ACMEServerMixin` | دالة |
| `أكمي_ستاندالون_HTTP_01_دوال_نيتوركيد_سيرفيرس` | `acme.standalone.HTTP01DualNetworkedServers` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير` | `acme.standalone.HTTP01RequestHandler` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_بارتيال_ينيت` | `acme.standalone.HTTP01RequestHandler.partial_init` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_دو_GET` | `acme.standalone.HTTP01RequestHandler.do_GET` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_سجل_ميساج` | `acme.standalone.HTTP01RequestHandler.log_message` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل` | `acme.standalone.HTTP01RequestHandler.handle` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_404` | `acme.standalone.HTTP01RequestHandler.handle_404` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_سيمبل_هتب_ريساورك` | `acme.standalone.HTTP01RequestHandler.handle_simple_http_resource` | دالة |
| `أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_فهرس` | `acme.standalone.HTTP01RequestHandler.handle_index` | دالة |
| `أكمي_ستاندالون_HTTP_01_سيرفير` | `acme.standalone.HTTP01Server` | دالة |
| `أكمي_ستاندالون_HTTP_سيرفير` | `acme.standalone.HTTPServer` | دالة |
| `أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس` | `acme.standalone.BaseDualNetworkedServers` | دالة |
| `أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_جيتسوكناميس` | `acme.standalone.BaseDualNetworkedServers.getsocknames` | دالة |
| `أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_سيرف_فوريفير` | `acme.standalone.BaseDualNetworkedServers.serve_forever` | دالة |
| `أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_شوتدون_اند_سيرفير_أغلق` | `acme.standalone.BaseDualNetworkedServers.shutdown_and_server_close` | دالة |
| `أكمي_فيلدس_RFC_3339_فيلد` | `acme.fields.RFC3339Field` | دالة |
| `أكمي_فيلدس_RFC_3339_فيلد_افتراضي_ديكودير` | `acme.fields.RFC3339Field.default_decoder` | دالة |
| `أكمي_فيلدس_RFC_3339_فيلد_افتراضي_ينكودير` | `acme.fields.RFC3339Field.default_encoder` | دالة |
| `أكمي_فيلدس_ثابت` | `acme.fields.Fixed` | دالة |
| `أكمي_فيلدس_ثابت_2` | `acme.fields.fixed` | دالة |
| `أكمي_فيلدس_ثابت_ديكود` | `acme.fields.Fixed.decode` | دالة |
| `أكمي_فيلدس_ثابت_ينكود` | `acme.fields.Fixed.encode` | دالة |
| `أكمي_فيلدس_رفك_3339` | `acme.fields.rfc3339` | دالة |
| `أكمي_كلينت_كلينت_V_2` | `acme.client.ClientV2` | دالة |
| `أكمي_كلينت_كلينت_V_2_إعادة_محاولة_بعد` | `acme.client.ClientV2.retry_after` | دالة |
| `أكمي_كلينت_كلينت_V_2_انسوير_تشالينج` | `acme.client.ClientV2.answer_challenge` | دالة |
| `أكمي_كلينت_كلينت_V_2_بداية_فيناليزاتيون` | `acme.client.ClientV2.begin_finalization` | دالة |
| `أكمي_كلينت_كلينت_V_2_بول` | `acme.client.ClientV2.poll` | دالة |
| `أكمي_كلينت_كلينت_V_2_بول_اند_فيناليز` | `acme.client.ClientV2.poll_and_finalize` | دالة |
| `أكمي_كلينت_كلينت_V_2_بول_اوثوريزاتيونس` | `acme.client.ClientV2.poll_authorizations` | دالة |
| `أكمي_كلينت_كلينت_V_2_بول_فيناليزاتيون` | `acme.client.ClientV2.poll_finalization` | دالة |
| `أكمي_كلينت_كلينت_V_2_جديد_اكاونت` | `acme.client.ClientV2.new_account` | دالة |
| `أكمي_كلينت_كلينت_V_2_جديد_وردير` | `acme.client.ClientV2.new_order` | دالة |
| `أكمي_كلينت_كلينت_V_2_جلب_ديريكتوري` | `acme.client.ClientV2.get_directory` | دالة |
| `أكمي_كلينت_كلينت_V_2_حدّث_ريجيستراتيون` | `acme.client.ClientV2.update_registration` | دالة |
| `أكمي_كلينت_كلينت_V_2_ريفوك` | `acme.client.ClientV2.revoke` | دالة |
| `أكمي_كلينت_كلينت_V_2_رينيوال_وقت` | `acme.client.ClientV2.renewal_time` | دالة |
| `أكمي_كلينت_كلينت_V_2_عطّل_اوثوريزاتيون` | `acme.client.ClientV2.deactivate_authorization` | دالة |
| `أكمي_كلينت_كلينت_V_2_عطّل_ريجيستراتيون` | `acme.client.ClientV2.deactivate_registration` | دالة |
| `أكمي_كلينت_كلينت_V_2_فيناليز_وردير` | `acme.client.ClientV2.finalize_order` | دالة |
| `أكمي_كلينت_كلينت_V_2_كويري_ريجيستراتيون` | `acme.client.ClientV2.query_registration` | دالة |
| `أكمي_كلينت_كلينت_V_2_يكستيرنال_اكاونت_ريكويريد` | `acme.client.ClientV2.external_account_required` | دالة |
| `أكمي_كلينت_كلينت_نيتورك` | `acme.client.ClientNetwork` | دالة |
| `أكمي_كلينت_كلينت_نيتورك_بوست` | `acme.client.ClientNetwork.post` | دالة |
| `أكمي_كلينت_كلينت_نيتورك_جلب` | `acme.client.ClientNetwork.get` | دالة |
| `أكمي_كلينت_كلينت_نيتورك_رأس` | `acme.client.ClientNetwork.head` | دالة |
| `أكمي_ميساجيس_اوثوريزاتيون` | `acme.messages.Authorization` | دالة |
| `أكمي_ميساجيس_اوثوريزاتيون_ريساورك` | `acme.messages.AuthorizationResource` | دالة |
| `أكمي_ميساجيس_تشالينج_بودي` | `acme.messages.ChallengeBody` | دالة |
| `أكمي_ميساجيس_تشالينج_بودي_إلى_بارتيال_جسون` | `acme.messages.ChallengeBody.to_partial_json` | دالة |
| `أكمي_ميساجيس_تشالينج_بودي_فيلدس_فروم_جسون` | `acme.messages.ChallengeBody.fields_from_json` | دالة |
| `أكمي_ميساجيس_تشالينج_بودي_ينكود` | `acme.messages.ChallengeBody.encode` | دالة |
| `أكمي_ميساجيس_تشالينج_ريساورك` | `acme.messages.ChallengeResource` | دالة |
| `أكمي_ميساجيس_جديد_اوثوريزاتيون` | `acme.messages.NewAuthorization` | دالة |
| `أكمي_ميساجيس_جديد_ريجيستراتيون` | `acme.messages.NewRegistration` | دالة |
| `أكمي_ميساجيس_جديد_وردير` | `acme.messages.NewOrder` | دالة |
| `أكمي_ميساجيس_حدّث_اوثوريزاتيون` | `acme.messages.UpdateAuthorization` | دالة |
| `أكمي_ميساجيس_حدّث_ريجيستراتيون` | `acme.messages.UpdateRegistration` | دالة |
| `أكمي_ميساجيس_خطأ` | `acme.messages.Error` | دالة |
| `أكمي_ميساجيس_خطأ_ويث_كود` | `acme.messages.Error.with_code` | دالة |
| `أكمي_ميساجيس_ديريكتوري` | `acme.messages.Directory` | دالة |
| `أكمي_ميساجيس_ديريكتوري_إلى_بارتيال_جسون` | `acme.messages.Directory.to_partial_json` | دالة |
| `أكمي_ميساجيس_ديريكتوري_فروم_جسون` | `acme.messages.Directory.from_json` | دالة |
| `أكمي_ميساجيس_ريجيستراتيون` | `acme.messages.Registration` | دالة |
| `أكمي_ميساجيس_ريجيستراتيون_إلى_بارتيال_جسون` | `acme.messages.Registration.to_partial_json` | دالة |
| `أكمي_ميساجيس_ريجيستراتيون_ريساورك` | `acme.messages.RegistrationResource` | دالة |
| `أكمي_ميساجيس_ريجيستراتيون_فروم_بيانات` | `acme.messages.Registration.from_data` | دالة |
| `أكمي_ميساجيس_ريجيستراتيون_فيلدس_إلى_بارتيال_جسون` | `acme.messages.Registration.fields_to_partial_json` | دالة |
| `أكمي_ميساجيس_ريساورك` | `acme.messages.Resource` | دالة |
| `أكمي_ميساجيس_ريساورك_بودي` | `acme.messages.ResourceBody` | دالة |
| `أكمي_ميساجيس_ريساورك_ويث_URI` | `acme.messages.ResourceWithURI` | دالة |
| `أكمي_ميساجيس_ريفوكاتيون` | `acme.messages.Revocation` | دالة |
| `أكمي_ميساجيس_رينيوال_معلومات` | `acme.messages.RenewalInfo` | دالة |
| `أكمي_ميساجيس_ستاتوس` | `acme.messages.Status` | دالة |
| `أكمي_ميساجيس_سيرتيفيكات_ريساورك` | `acme.messages.CertificateResource` | دالة |
| `أكمي_ميساجيس_سيرتيفيكات_ريكويست` | `acme.messages.CertificateRequest` | دالة |
| `أكمي_ميساجيس_وردير` | `acme.messages.Order` | دالة |
| `أكمي_ميساجيس_وردير_ريساورك` | `acme.messages.OrderResource` | دالة |
| `أكمي_ميساجيس_يدينتيفير` | `acme.messages.Identifier` | دالة |
| `أكمي_ميساجيس_يدينتيفير_نوع` | `acme.messages.IdentifierType` | دالة |
| `أكمي_ميساجيس_يس_اكم_خطأ` | `acme.messages.is_acme_error` | دالة |
| `أكمي_ميساجيس_يكستيرنال_اكاونت_بيندينج` | `acme.messages.ExternalAccountBinding` | دالة |
| `أكمي_ميساجيس_يكستيرنال_اكاونت_بيندينج_فروم_بيانات` | `acme.messages.ExternalAccountBinding.from_data` | دالة |
| `أكمي_وتيل_طبّق_مفاتيح` | `acme.util.map_keys` | دالة |
| `أكمي_يرورس_ARI_خطأ` | `acme.errors.ARIError` | دالة |
| `أكمي_يرورس_باد_نونك` | `acme.errors.BadNonce` | دالة |
| `أكمي_يرورس_بول_خطأ` | `acme.errors.PollError` | دالة |
| `أكمي_يرورس_خطأ` | `acme.errors.Error` | دالة |
| `أكمي_يرورس_ديبيندينسي_خطأ` | `acme.errors.DependencyError` | دالة |
| `أكمي_يرورس_ستشيما_فاليداتيون_خطأ` | `acme.errors.SchemaValidationError` | دالة |
| `أكمي_يرورس_فاليداتيون_خطأ` | `acme.errors.ValidationError` | دالة |
| `أكمي_يرورس_كلينت_خطأ` | `acme.errors.ClientError` | دالة |
| `أكمي_يرورس_كونفليكت_خطأ` | `acme.errors.ConflictError` | دالة |
| `أكمي_يرورس_مهلة_خطأ` | `acme.errors.TimeoutError` | دالة |
| `أكمي_يرورس_ميسينج_نونك` | `acme.errors.MissingNonce` | دالة |
| `أكمي_يرورس_نونك_خطأ` | `acme.errors.NonceError` | دالة |
| `أكمي_يرورس_ونيكسبيكتيد_حدّث` | `acme.errors.UnexpectedUpdate` | دالة |
| `أكمي_يرورس_ويلدكارد_ونسوبورتيد_خطأ` | `acme.errors.WildcardUnsupportedError` | دالة |
| `أكمي_يرورس_يسوانك_خطأ` | `acme.errors.IssuanceError` | دالة |
| `أكمي_تشالينجيس_DNS01_LABEL` | `acme.challenges.DNS01.LABEL` | ثابت |
| `أكمي_تشالينجيس_DNS_LABEL` | `acme.challenges.DNS.LABEL` | ثابت |
| `أكمي_تشالينجيس_HTTP_01_ريسبونس_PORT` | `acme.challenges.HTTP01Response.PORT` | ثابت |
| `أكمي_تشالينجيس_HTTP_01_ريسبونس_وهيتيسباك_كوتسيت` | `acme.challenges.HTTP01Response.WHITESPACE_CUTSET` | ثابت |
| `أكمي_تشالينجيس_هتب01_URI_ROOT_PATH` | `acme.challenges.HTTP01.URI_ROOT_PATH` | ثابت |
| `أكمي_كلينت_افتراضي_نيتورك_مهلة` | `acme.client.DEFAULT_NETWORK_TIMEOUT` | ثابت |
| `أكمي_كلينت_كلينت_نيتورك_JOSE_كونتينت_TYPE` | `acme.client.ClientNetwork.JOSE_CONTENT_TYPE` | ثابت |
| `أكمي_كلينت_كلينت_نيتورك_JSON_ERROR_كونتينت_TYPE` | `acme.client.ClientNetwork.JSON_ERROR_CONTENT_TYPE` | ثابت |
| `أكمي_كلينت_كلينت_نيتورك_JSON_كونتينت_TYPE` | `acme.client.ClientNetwork.JSON_CONTENT_TYPE` | ثابت |
| `أكمي_كلينت_كلينت_نيتورك_ريبلي_NONCE_هيدير` | `acme.client.ClientNetwork.REPLAY_NONCE_HEADER` | ثابت |
| `أكمي_ميساجيس_ERROR_بريفيكس` | `acme.messages.ERROR_PREFIX` | ثابت |
