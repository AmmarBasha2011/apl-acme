"""مولّد تلقائياً — مكتبة acme لـ APL.

بروتوكول ACME.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACME_FUNCS = {
    "أكمي_تشالينجيس_DNS": "acme.challenges.DNS",
    "أكمي_تشالينجيس_DNS01": "acme.challenges.DNS01",
    "أكمي_تشالينجيس_DNS01_فاليداتيون": "acme.challenges.DNS01.validation",
    "أكمي_تشالينجيس_DNS01_فاليداتيون_دومين_اسم": "acme.challenges.DNS01.validation_domain_name",
    "أكمي_تشالينجيس_DNS_01_ريسبونس": "acme.challenges.DNS01Response",
    "أكمي_تشالينجيس_DNS_01_ريسبونس_سيمبل_فيريفي": "acme.challenges.DNS01Response.simple_verify",
    "أكمي_تشالينجيس_DNS_تشيك_فاليداتيون": "acme.challenges.DNS.check_validation",
    "أكمي_تشالينجيس_DNS_جين_ريسبونس": "acme.challenges.DNS.gen_response",
    "أكمي_تشالينجيس_DNS_جين_فاليداتيون": "acme.challenges.DNS.gen_validation",
    "أكمي_تشالينجيس_DNS_ريسبونس": "acme.challenges.DNSResponse",
    "أكمي_تشالينجيس_DNS_ريسبونس_تشيك_فاليداتيون": "acme.challenges.DNSResponse.check_validation",
    "أكمي_تشالينجيس_DNS_فاليداتيون_دومين_اسم": "acme.challenges.DNS.validation_domain_name",
    "أكمي_تشالينجيس_HTTP_01_ريسبونس": "acme.challenges.HTTP01Response",
    "أكمي_تشالينجيس_HTTP_01_ريسبونس_سيمبل_فيريفي": "acme.challenges.HTTP01Response.simple_verify",
    "أكمي_تشالينجيس_تشالينج": "acme.challenges.Challenge",
    "أكمي_تشالينجيس_تشالينج_ريسبونس": "acme.challenges.ChallengeResponse",
    "أكمي_تشالينجيس_تشالينج_ريسبونس_إلى_بارتيال_جسون": "acme.challenges.ChallengeResponse.to_partial_json",
    "أكمي_تشالينجيس_تشالينج_فروم_جسون": "acme.challenges.Challenge.from_json",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج": "acme.challenges.KeyAuthorizationChallenge",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس": "acme.challenges.KeyAuthorizationChallenge.response",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_2": "acme.challenges.KeyAuthorizationChallengeResponse",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_إلى_بارتيال_جسون": "acme.challenges.KeyAuthorizationChallengeResponse.to_partial_json",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_اند_فاليداتيون": "acme.challenges.KeyAuthorizationChallenge.response_and_validation",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_ريسبونس_فيريفي": "acme.challenges.KeyAuthorizationChallengeResponse.verify",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_فاليداتيون": "acme.challenges.KeyAuthorizationChallenge.validation",
    "أكمي_تشالينجيس_مفتاح_اوثوريزاتيون_تشالينج_مفتاح_اوثوريزاتيون": "acme.challenges.KeyAuthorizationChallenge.key_authorization",
    "أكمي_تشالينجيس_هتب01": "acme.challenges.HTTP01",
    "أكمي_تشالينجيس_هتب01_فاليداتيون": "acme.challenges.HTTP01.validation",
    "أكمي_تشالينجيس_هتب01_وري": "acme.challenges.HTTP01.uri",
    "أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج": "acme.challenges.UnrecognizedChallenge",
    "أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج_إلى_بارتيال_جسون": "acme.challenges.UnrecognizedChallenge.to_partial_json",
    "أكمي_تشالينجيس_ونريكوجنيزيد_تشالينج_فروم_جسون": "acme.challenges.UnrecognizedChallenge.from_json",
    "أكمي_جوس_JWS": "acme.jws.JWS",
    "أكمي_جوس_JWS_سيجن": "acme.jws.JWS.sign",
    "أكمي_جوس_سيجناتور": "acme.jws.Signature",
    "أكمي_جوس_هيدير": "acme.jws.Header",
    "أكمي_ستاندالون_ACME_سيرفير_ميكسين": "acme.standalone.ACMEServerMixin",
    "أكمي_ستاندالون_HTTP_01_دوال_نيتوركيد_سيرفيرس": "acme.standalone.HTTP01DualNetworkedServers",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير": "acme.standalone.HTTP01RequestHandler",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_بارتيال_ينيت": "acme.standalone.HTTP01RequestHandler.partial_init",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_دو_GET": "acme.standalone.HTTP01RequestHandler.do_GET",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_سجل_ميساج": "acme.standalone.HTTP01RequestHandler.log_message",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل": "acme.standalone.HTTP01RequestHandler.handle",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_404": "acme.standalone.HTTP01RequestHandler.handle_404",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_سيمبل_هتب_ريساورك": "acme.standalone.HTTP01RequestHandler.handle_simple_http_resource",
    "أكمي_ستاندالون_HTTP_01_ريكويست_هاندلير_هاندل_فهرس": "acme.standalone.HTTP01RequestHandler.handle_index",
    "أكمي_ستاندالون_HTTP_01_سيرفير": "acme.standalone.HTTP01Server",
    "أكمي_ستاندالون_HTTP_سيرفير": "acme.standalone.HTTPServer",
    "أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس": "acme.standalone.BaseDualNetworkedServers",
    "أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_جيتسوكناميس": "acme.standalone.BaseDualNetworkedServers.getsocknames",
    "أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_سيرف_فوريفير": "acme.standalone.BaseDualNetworkedServers.serve_forever",
    "أكمي_ستاندالون_أساس_دوال_نيتوركيد_سيرفيرس_شوتدون_اند_سيرفير_أغلق": "acme.standalone.BaseDualNetworkedServers.shutdown_and_server_close",
    "أكمي_فيلدس_RFC_3339_فيلد": "acme.fields.RFC3339Field",
    "أكمي_فيلدس_RFC_3339_فيلد_افتراضي_ديكودير": "acme.fields.RFC3339Field.default_decoder",
    "أكمي_فيلدس_RFC_3339_فيلد_افتراضي_ينكودير": "acme.fields.RFC3339Field.default_encoder",
    "أكمي_فيلدس_ثابت": "acme.fields.Fixed",
    "أكمي_فيلدس_ثابت_2": "acme.fields.fixed",
    "أكمي_فيلدس_ثابت_ديكود": "acme.fields.Fixed.decode",
    "أكمي_فيلدس_ثابت_ينكود": "acme.fields.Fixed.encode",
    "أكمي_فيلدس_رفك_3339": "acme.fields.rfc3339",
    "أكمي_كلينت_كلينت_V_2": "acme.client.ClientV2",
    "أكمي_كلينت_كلينت_V_2_إعادة_محاولة_بعد": "acme.client.ClientV2.retry_after",
    "أكمي_كلينت_كلينت_V_2_انسوير_تشالينج": "acme.client.ClientV2.answer_challenge",
    "أكمي_كلينت_كلينت_V_2_بداية_فيناليزاتيون": "acme.client.ClientV2.begin_finalization",
    "أكمي_كلينت_كلينت_V_2_بول": "acme.client.ClientV2.poll",
    "أكمي_كلينت_كلينت_V_2_بول_اند_فيناليز": "acme.client.ClientV2.poll_and_finalize",
    "أكمي_كلينت_كلينت_V_2_بول_اوثوريزاتيونس": "acme.client.ClientV2.poll_authorizations",
    "أكمي_كلينت_كلينت_V_2_بول_فيناليزاتيون": "acme.client.ClientV2.poll_finalization",
    "أكمي_كلينت_كلينت_V_2_جديد_اكاونت": "acme.client.ClientV2.new_account",
    "أكمي_كلينت_كلينت_V_2_جديد_وردير": "acme.client.ClientV2.new_order",
    "أكمي_كلينت_كلينت_V_2_جلب_ديريكتوري": "acme.client.ClientV2.get_directory",
    "أكمي_كلينت_كلينت_V_2_حدّث_ريجيستراتيون": "acme.client.ClientV2.update_registration",
    "أكمي_كلينت_كلينت_V_2_ريفوك": "acme.client.ClientV2.revoke",
    "أكمي_كلينت_كلينت_V_2_رينيوال_وقت": "acme.client.ClientV2.renewal_time",
    "أكمي_كلينت_كلينت_V_2_عطّل_اوثوريزاتيون": "acme.client.ClientV2.deactivate_authorization",
    "أكمي_كلينت_كلينت_V_2_عطّل_ريجيستراتيون": "acme.client.ClientV2.deactivate_registration",
    "أكمي_كلينت_كلينت_V_2_فيناليز_وردير": "acme.client.ClientV2.finalize_order",
    "أكمي_كلينت_كلينت_V_2_كويري_ريجيستراتيون": "acme.client.ClientV2.query_registration",
    "أكمي_كلينت_كلينت_V_2_يكستيرنال_اكاونت_ريكويريد": "acme.client.ClientV2.external_account_required",
    "أكمي_كلينت_كلينت_نيتورك": "acme.client.ClientNetwork",
    "أكمي_كلينت_كلينت_نيتورك_بوست": "acme.client.ClientNetwork.post",
    "أكمي_كلينت_كلينت_نيتورك_جلب": "acme.client.ClientNetwork.get",
    "أكمي_كلينت_كلينت_نيتورك_رأس": "acme.client.ClientNetwork.head",
    "أكمي_ميساجيس_اوثوريزاتيون": "acme.messages.Authorization",
    "أكمي_ميساجيس_اوثوريزاتيون_ريساورك": "acme.messages.AuthorizationResource",
    "أكمي_ميساجيس_تشالينج_بودي": "acme.messages.ChallengeBody",
    "أكمي_ميساجيس_تشالينج_بودي_إلى_بارتيال_جسون": "acme.messages.ChallengeBody.to_partial_json",
    "أكمي_ميساجيس_تشالينج_بودي_فيلدس_فروم_جسون": "acme.messages.ChallengeBody.fields_from_json",
    "أكمي_ميساجيس_تشالينج_بودي_ينكود": "acme.messages.ChallengeBody.encode",
    "أكمي_ميساجيس_تشالينج_ريساورك": "acme.messages.ChallengeResource",
    "أكمي_ميساجيس_جديد_اوثوريزاتيون": "acme.messages.NewAuthorization",
    "أكمي_ميساجيس_جديد_ريجيستراتيون": "acme.messages.NewRegistration",
    "أكمي_ميساجيس_جديد_وردير": "acme.messages.NewOrder",
    "أكمي_ميساجيس_حدّث_اوثوريزاتيون": "acme.messages.UpdateAuthorization",
    "أكمي_ميساجيس_حدّث_ريجيستراتيون": "acme.messages.UpdateRegistration",
    "أكمي_ميساجيس_خطأ": "acme.messages.Error",
    "أكمي_ميساجيس_خطأ_ويث_كود": "acme.messages.Error.with_code",
    "أكمي_ميساجيس_ديريكتوري": "acme.messages.Directory",
    "أكمي_ميساجيس_ديريكتوري_إلى_بارتيال_جسون": "acme.messages.Directory.to_partial_json",
    "أكمي_ميساجيس_ديريكتوري_فروم_جسون": "acme.messages.Directory.from_json",
    "أكمي_ميساجيس_ريجيستراتيون": "acme.messages.Registration",
    "أكمي_ميساجيس_ريجيستراتيون_إلى_بارتيال_جسون": "acme.messages.Registration.to_partial_json",
    "أكمي_ميساجيس_ريجيستراتيون_ريساورك": "acme.messages.RegistrationResource",
    "أكمي_ميساجيس_ريجيستراتيون_فروم_بيانات": "acme.messages.Registration.from_data",
    "أكمي_ميساجيس_ريجيستراتيون_فيلدس_إلى_بارتيال_جسون": "acme.messages.Registration.fields_to_partial_json",
    "أكمي_ميساجيس_ريساورك": "acme.messages.Resource",
    "أكمي_ميساجيس_ريساورك_بودي": "acme.messages.ResourceBody",
    "أكمي_ميساجيس_ريساورك_ويث_URI": "acme.messages.ResourceWithURI",
    "أكمي_ميساجيس_ريفوكاتيون": "acme.messages.Revocation",
    "أكمي_ميساجيس_رينيوال_معلومات": "acme.messages.RenewalInfo",
    "أكمي_ميساجيس_ستاتوس": "acme.messages.Status",
    "أكمي_ميساجيس_سيرتيفيكات_ريساورك": "acme.messages.CertificateResource",
    "أكمي_ميساجيس_سيرتيفيكات_ريكويست": "acme.messages.CertificateRequest",
    "أكمي_ميساجيس_وردير": "acme.messages.Order",
    "أكمي_ميساجيس_وردير_ريساورك": "acme.messages.OrderResource",
    "أكمي_ميساجيس_يدينتيفير": "acme.messages.Identifier",
    "أكمي_ميساجيس_يدينتيفير_نوع": "acme.messages.IdentifierType",
    "أكمي_ميساجيس_يس_اكم_خطأ": "acme.messages.is_acme_error",
    "أكمي_ميساجيس_يكستيرنال_اكاونت_بيندينج": "acme.messages.ExternalAccountBinding",
    "أكمي_ميساجيس_يكستيرنال_اكاونت_بيندينج_فروم_بيانات": "acme.messages.ExternalAccountBinding.from_data",
    "أكمي_وتيل_طبّق_مفاتيح": "acme.util.map_keys",
    "أكمي_يرورس_ARI_خطأ": "acme.errors.ARIError",
    "أكمي_يرورس_باد_نونك": "acme.errors.BadNonce",
    "أكمي_يرورس_بول_خطأ": "acme.errors.PollError",
    "أكمي_يرورس_خطأ": "acme.errors.Error",
    "أكمي_يرورس_ديبيندينسي_خطأ": "acme.errors.DependencyError",
    "أكمي_يرورس_ستشيما_فاليداتيون_خطأ": "acme.errors.SchemaValidationError",
    "أكمي_يرورس_فاليداتيون_خطأ": "acme.errors.ValidationError",
    "أكمي_يرورس_كلينت_خطأ": "acme.errors.ClientError",
    "أكمي_يرورس_كونفليكت_خطأ": "acme.errors.ConflictError",
    "أكمي_يرورس_مهلة_خطأ": "acme.errors.TimeoutError",
    "أكمي_يرورس_ميسينج_نونك": "acme.errors.MissingNonce",
    "أكمي_يرورس_نونك_خطأ": "acme.errors.NonceError",
    "أكمي_يرورس_ونيكسبيكتيد_حدّث": "acme.errors.UnexpectedUpdate",
    "أكمي_يرورس_ويلدكارد_ونسوبورتيد_خطأ": "acme.errors.WildcardUnsupportedError",
    "أكمي_يرورس_يسوانك_خطأ": "acme.errors.IssuanceError",
}

ACME_CONSTS = {
    "أكمي_تشالينجيس_DNS01_LABEL": "acme.challenges.DNS01.LABEL",
    "أكمي_تشالينجيس_DNS_LABEL": "acme.challenges.DNS.LABEL",
    "أكمي_تشالينجيس_HTTP_01_ريسبونس_PORT": "acme.challenges.HTTP01Response.PORT",
    "أكمي_تشالينجيس_HTTP_01_ريسبونس_وهيتيسباك_كوتسيت": "acme.challenges.HTTP01Response.WHITESPACE_CUTSET",
    "أكمي_تشالينجيس_هتب01_URI_ROOT_PATH": "acme.challenges.HTTP01.URI_ROOT_PATH",
    "أكمي_كلينت_افتراضي_نيتورك_مهلة": "acme.client.DEFAULT_NETWORK_TIMEOUT",
    "أكمي_كلينت_كلينت_نيتورك_JOSE_كونتينت_TYPE": "acme.client.ClientNetwork.JOSE_CONTENT_TYPE",
    "أكمي_كلينت_كلينت_نيتورك_JSON_ERROR_كونتينت_TYPE": "acme.client.ClientNetwork.JSON_ERROR_CONTENT_TYPE",
    "أكمي_كلينت_كلينت_نيتورك_JSON_كونتينت_TYPE": "acme.client.ClientNetwork.JSON_CONTENT_TYPE",
    "أكمي_كلينت_كلينت_نيتورك_ريبلي_NONCE_هيدير": "acme.client.ClientNetwork.REPLAY_NONCE_HEADER",
    "أكمي_ميساجيس_ERROR_بريفيكس": "acme.messages.ERROR_PREFIX",
}

IMPORT_MODULES = ['acme', 'acme.challenges', 'acme.client', 'acme.errors', 'acme.fields', 'acme.jws', 'acme.messages', 'acme.standalone', 'acme.util']
IMPORT_CHECK = r"(?<![\w.])(?:acme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACME_HELP = [
    "# acme - بروتوكول ACME",
]

_ACME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACME_CONSTS:
        return ACME_CONSTS[word]
    if word in ACME_FUNCS:
        return ACME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACME_TOKEN.sub(_acme_replace, text)
