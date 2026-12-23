# Alice Worker TTS

Интеграция синтеза речи для Home Assistant Assist. Требуется отдельно развёрнутый Cloudflare Worker с GET /health и POST /tts. После установки перезапустите Home Assistant и добавьте Alice Worker TTS через устройства и службы. Введите HTTPS-адрес Worker без /tts и API_KEY. Текст для синтеза передаётся Cloudflare и Яндексу.
