# Discord Cloner × BlazeCode

## Najbardziej zaawansowane narzędzie do klonowania serwerów Discord. Kopiuje wszystko - od nazwy serwera, przez role, kanały, emoji, aż po wiadomości na każdym kanale tekstowym z użyciem webhooków. Działa na tokenie użytkownika, nie wymaga bota ani dodatkowych permisji.

# Co Klonuje

- Nazwa serwera, ikona, banner, splash
- Wszystkie role z kolorami, permisjami, hoist, mentionable
- Kategorie z permission overwrites
- Kanały tekstowe z topic, slowmode, nsfw, permisjami
- Kanały głosowe z bitrate, user limit, permisjami
- Wszystkie emoji (statyczne)
- Wiadomości tekstowe przez webhooki (do 1000 na kanał, najstarsze pierwsze)
- Embedy w wiadomościach (title, description, color, fields, images, thumbnails, footers)
- Ustawienia serwera (verification level, notifications, content filter)
- Dopasowanie kanałów po nazwie (legit-checki → legit-checki)

# Wymagania
- Python 3.8+
- Token konta Discord
- Serwer docelowy gdzie masz permisje **administratora**

# Instalacja

```
pip install requests colorama
```

# Uruchomienie
```
python dcb.py
```
# Jak działa

- Wrzucasz token
- Wybierasz serwer źródłowy (co chcesz sklonować)
- Wybierasz serwer docelowy (gdzie ma to wylądować - może być ten sam, wtedy się nadpisze)
- Program czyści docelowy serwer, kopiuje wszystko i wysyła wiadomości

# Struktura plikow

``dcb.py`` - główny plik aplikacji
``dcb_lang.json`` - zapis wybranego języka (automatycznie tworzony)

# Uwagi

- Nie używaj na serwerach gdzie nie masz uprawnień
- Klonowanie większego serwera może chwilę potrwać ze względu na rate limiting Discorda
- Token nie jest nigdzie wysyłany poza oficjalne API Discorda
- Jak coś się wysypie - sprawdź czy token jest ważny i czy masz admina na serwerze docelowym

# Discord Cloner × BlazeCode

## The most advanced Discord server cloning tool. Copies everything - server name, roles, channels, emojis, and messages on every text channel using webhooks. Works on user token, no bot or additional permissions required.

---

# What It Clones

- Server name, icon, banner, splash
- All roles with colors, permissions, hoist, mentionable
- Categories with permission overwrites
- Text channels with topic, slowmode, nsfw, permissions
- Voice channels with bitrate, user limit, permissions
- All static emojis
- Text messages via webhooks (up to 1000 per channel, oldest first)
- Message embeds (title, description, color, fields, images, thumbnails, footers)
- Server settings (verification level, notifications, content filter)
- Channel matching by name (legit-checki → legit-checki)

---

# Requirements

- Python 3.8+
- Discord account token
- Target server where you have **administrator** permissions

---

# Installation

```
pip install requests colorama
```

---

# Usage

```
python dcb.py
```

Or just double-click the file.

---

# How It Works

- Enter your token
- Select source server (what to clone)
- Select target server (where to clone - can be the same one, it will overwrite)
- Program cleans the target server, copies everything, and sends messages

---

# File Structure

- `dcb.py` - main application file
- `dcb_lang.json` - saved language preference (created automatically)

---

# Notes

- Don't use on servers where you don't have permissions
- Cloning a larger server may take a while due to Discord's rate limiting
- Token is never sent anywhere except Discord's official API
- If something breaks - check if your token is valid and you have admin on the target server
