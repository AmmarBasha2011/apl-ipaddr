# مكتبة ipaddr للغة APL

مكتبة ipaddr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ipaddr`.

## التثبيت

```
عمار مكتبة تحميل ipaddr
```

أو من داخل مشروعك:

```apl
استورد ipaddr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ipaddr`، فلازم تكون متسطبة:

```
pip install ipaddr
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 17، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبادر_IP_ادريس` | `ipaddr.IPAddress` | دالة |
| `يبادر_IP_نيتورك` | `ipaddr.IPNetwork` | دالة |
| `يبادر_I_بف_4_ادريس` | `ipaddr.IPv4Address` | دالة |
| `يبادر_I_بف_4_نيتورك` | `ipaddr.IPv4Network` | دالة |
| `يبادر_I_بف_4_نيتورك_هل_RFC_1918` | `ipaddr.IPv4Network.IsRFC1918` | دالة |
| `يبادر_I_بف_4_نيتورك_هل_لوباك` | `ipaddr.IPv4Network.IsLoopback` | دالة |
| `يبادر_I_بف_4_نيتورك_هل_لينك_لوكال` | `ipaddr.IPv4Network.IsLinkLocal` | دالة |
| `يبادر_I_بف_4_نيتورك_هل_مولتيكاست` | `ipaddr.IPv4Network.IsMulticast` | دالة |
| `يبادر_I_بف_6_ادريس` | `ipaddr.IPv6Address` | دالة |
| `يبادر_I_بف_6_نيتورك` | `ipaddr.IPv6Network` | دالة |
| `يبادر_ادريس_قيمة_خطأ` | `ipaddr.AddressValueError` | دالة |
| `يبادر_اطوِ_ادريس_قائمة` | `ipaddr.collapse_address_list` | دالة |
| `يبادر_جلب_ميكسيد_نوع_مفتاح` | `ipaddr.get_mixed_type_key` | دالة |
| `يبادر_سوماريز_ادريس_مدى` | `ipaddr.summarize_address_range` | دالة |
| `يبادر_ف_4_صحيح_إلى_باكيد` | `ipaddr.v4_int_to_packed` | دالة |
| `يبادر_ف_6_صحيح_إلى_باكيد` | `ipaddr.v6_int_to_packed` | دالة |
| `يبادر_نيتماسك_قيمة_خطأ` | `ipaddr.NetmaskValueError` | دالة |
| `يبادر_يبف4لينجث` | `ipaddr.IPV4LENGTH` | ثابت |
| `يبادر_يبف6لينجث` | `ipaddr.IPV6LENGTH` | ثابت |
