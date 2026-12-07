# Per-city SOC connections (milestone 1)

Use the existing server-only Django deployment settings module, typically
`/etc/labtech/deployment_settings.py`. Do not commit secrets or put them in
a browser-visible city form. Example (replace city IDs and URLs):

```python
import os

CYBERCITY_SOC_CONNECTIONS = {
    "1": {
        "wazuh": {
            "url": "https://wazuh.city1.example.test:55000",
            "user": "labtech-reader",
            "password": os.environ["CITY1_WAZUH_PASSWORD"],
            "ca_bundle": "/etc/labtech/ca/city1.pem",
        },
        "wazuh_indexer": {
            "url": "https://indexer.city1.example.test:9200",
            "user": "labtech-reader",
            "password": os.environ["CITY1_INDEXER_PASSWORD"],
            "ca_bundle": "/etc/labtech/ca/city1.pem",
        },
        "checkmk": {
            "url": "https://checkmk.city1.example.test/city1",
            "user": "automation",
            "secret": os.environ["CITY1_CHECKMK_SECRET"],
            "api_version": "1.0",
            "ca_bundle": "/etc/labtech/ca/city1.pem",
        },
    },
}
# Optional explicit migration binding for the existing global settings:
# CYBERCITY_SOC_LEGACY_CITY_ID = 1
```

Configure another complete profile for every additional city. The optional
CA bundle defaults to the system Requests trust store. Keep certificate
verification enabled. Use a read-only service account for each appliance.

Existing single-city deployments without profiles keep their global settings.
Before creating a second city, explicitly bind legacy settings to the original
city or migrate it to a complete profile. Without an explicit binding,
multi-city deployments fail closed rather than sharing credentials. A city
with an explicit profile never falls back to legacy values, even if incomplete.
The no-city adapter interface remains for standalone diagnostics only.

Provide secrets to the web and Celery worker processes through protected
service environment files or a server-side secret manager. Restart web,
worker and beat after changing deployment settings. No schema migration
is required for this server-side configuration.

Validation:
```bash
python manage.py check
python manage.py test app.tests.test_cybercity_soc_connections app.tests.test_cybercity_soc_checkmk app.tests.test_cybercity_soc_checkmk_live app.tests.test_cybercity_soc_checkmk_mapping app.tests.test_cybercity_soc_checkmk_capture app.tests.test_cybercity_soc_checkmk_polling app.tests.test_cybercity_soc_wazuh app.tests.test_cybercity_soc_wazuh_indexer app.tests.test_cybercity_soc_wazuh_mapping app.tests.test_cybercity_soc_wazuh_history app.tests.test_cybercity_soc_wazuh_tasks --settings=app.test_settings
```

Live acceptance: configure two independent appliances of each type; map the
same host/agent ID in each city and confirm distinct results and credentials
in both manual views and scheduled captures. Disconnect one appliance and
confirm the other city remains operational. No live validation is implied
by mocked HTTP tests.
