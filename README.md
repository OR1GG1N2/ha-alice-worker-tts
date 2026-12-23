# Alice Worker TTS

Интеграция синтеза речи для Home Assistant Assist. Требуется отдельно развёрнутый Cloudflare Worker с GET /health и POST /tts. После установки перезапустите Home Assistant и добавьте Alice Worker TTS через устройства и службы. Введите HTTPS-адрес Worker без /tts и API_KEY. Текст для синтеза передаётся Cloudflare и Яндексу.

## Установка через Marketplace

1. В Home Assistant откройте **Настройки → Marketplace → Добавить по ссылке**.
2. Введите `OR1GG1N2/ha-alice-worker-tts`. Если потребуется, подключите GitHub и выберите тип «Интеграция».
3. Установите Alice Worker TTS и перезапустите Home Assistant.
4. В **Настройки → Устройства и службы → Добавить интеграцию** найдите Alice Worker TTS.
5. Введите адрес вида `https://alice-tts.example.workers.dev` и ключ доступа к Worker. Секрет Яндекса хранится только в Cloudflare.
6. В настройках голосового ассистента выберите Alice Worker, русский язык и голос.

При добавлении интеграции проверяется доступ к Worker. Для проверки синтеза отправьте команду через Assist или вызовите `tts.speak`. Синтез зависит от доступности неофициального сервера Яндекса.
