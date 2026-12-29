Last updated: 2026-12-06

# مكتبة automtu للغة APL

مكتبة automtu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `automtu`.

## التثبيت

```
عمار مكتبة تحميل automtu
```

أو من داخل مشروعك:

```apl
استورد automtu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `automtu`، فلازم تكون متسطبة:

```
pip install automtu
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتومتو_اوتبوت_اوتبوت_نمط` | `automtu.output.OutputMode` | دالة |
| `اوتومتو_اوتبوت_اوتبوت_نمط_فاليدات` | `automtu.output.OutputMode.validate` | دالة |
| `اوتومتو_اوتبوت_لوجير` | `automtu.output.Logger` | دالة |
| `اوتومتو_اوتبوت_لوجير_سجل` | `automtu.output.Logger.log` | دالة |
| `اوتومتو_اوتبوت_يميت_جسون` | `automtu.output.emit_json` | دالة |
| `اوتومتو_اوتبوت_يميت_سينجل_رقم` | `automtu.output.emit_single_number` | دالة |
| `اوتومتو_بمتو_بروب_بمتو` | `automtu.pmtu.probe_pmtu` | دالة |
| `اوتومتو_بيرسيست_بيرسيست_دوكير` | `automtu.persist.persist_docker` | دالة |
| `اوتومتو_بيرسيست_بيرسيست_سيستيمد` | `automtu.persist.persist_systemd` | دالة |
| `اوتومتو_بيرسيست_ونينستال_دوكير` | `automtu.persist.uninstall_docker` | دالة |
| `اوتومتو_بيرسيست_ونينستال_سيستيمد` | `automtu.persist.uninstall_systemd` | دالة |
| `اوتومتو_دوكير_ديتيكت_دوكير_يفاسيس` | `automtu.docker.detect_docker_ifaces` | دالة |
| `اوتومتو_كلي_بويلد_بارسير` | `automtu.cli.build_parser` | دالة |
| `اوتومتو_كور_شغّل_اوتومتو` | `automtu.core.run_automtu` | دالة |
| `اوتومتو_كور_نتيجة` | `automtu.core.Result` | دالة |
| `اوتومتو_نيت_افتراضي_راوت_وسيس_يفاك` | `automtu.net.default_route_uses_iface` | دالة |
| `اوتومتو_نيت_اقرأ_يفاك_متو` | `automtu.net.read_iface_mtu` | دالة |
| `اوتومتو_نيت_ديتيكت_يجريس_يفاك` | `automtu.net.detect_egress_iface` | دالة |
| `اوتومتو_نيت_ريكوير_روت` | `automtu.net.require_root` | دالة |
| `اوتومتو_نيت_ضبط_يفاك_متو` | `automtu.net.set_iface_mtu` | دالة |
| `اوتومتو_نيت_قائمة_يفاسيس` | `automtu.net.list_ifaces` | دالة |
| `اوتومتو_نيت_يفاك_يكسيستس` | `automtu.net.iface_exists` | دالة |
| `اوتومتو_وج_وج_بير_يندبوينتس` | `automtu.wg.wg_peer_endpoints` | دالة |
| `اوتومتو_وج_وج_هل_اكتيف` | `automtu.wg.wg_is_active` | دالة |
