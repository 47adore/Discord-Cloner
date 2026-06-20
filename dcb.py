import os, sys, json, time, base64, traceback

# =====================================================
# Discord Cloner - by BlazeCode
# (c) 2026 BlazeCode. Wszelkie prawa zastrzezone.
# Wersja: v1.0
# =====================================================

os.system("title Discord Cloner - BlazeCode")

try:
    import requests
    from colorama import init, Fore, Style, Back
    init(autoreset=True)
except ImportError:
    os.system("pip install requests colorama -q")
    import requests
    from colorama import init, Fore, Style, Back
    init(autoreset=True)

M1 = Fore.LIGHTCYAN_EX
M2 = Fore.CYAN
W = Fore.WHITE
R = Fore.LIGHTMAGENTA_EX
R2 = Fore.MAGENTA
P = Fore.LIGHTRED_EX
B = Fore.LIGHTBLACK_EX
RS = Style.RESET_ALL
BO = Style.BRIGHT

LANG_FILE = "dcb_lang.json"

lang = {
    "PL": {
        "token_prompt": "Wprowadz token Discorda:",
        "fetching": "Pobieram serwery...",
        "select_server": "Wybierz serwer ZRODLOWY do sklonowania:",
        "select_target": "Wybierz serwer DOCELOWY (gdzie sklonowac):",
        "cloning": "Klonowanie serwera",
        "done": "Wszystko zostalo sklonowane.",
        "error": "Blad:",
        "invalid": "Nieprawidlowy wybor.",
        "no_servers": "Nie znaleziono serwerow na tym tokenie.",
        "clone_channels": "Klonuje kanaly...",
        "clone_roles": "Klonuje role...",
        "clone_messages": "Wysylam wiadomosci przez webhooki...",
        "server_list": "Lista serwerow:",
        "connecting": "Lacze z Discordem...",
        "connected": "Polaczono jako:",
        "clone_emoji": "Klonuje emoji...",
        "press_enter": "Nacisnij Enter aby kontynuowac...",
        "cleaning": "Czyszcze docelowy serwer...",
        "deleting_channels": "Usuwam istniejace kanaly...",
        "deleting_roles": "Usuwam istniejace role...",
        "preparing": "Przygotowuje serwer docelowy...",
        "matching": "Dopasowuje kanaly...",
        "sending": "Wysylam wiadomosci:",
        "webhook_created": "Webhook utworzony:",
        "messages_sent": "wiadomosci wyslanych",
        "ask_messages": "Czy chcesz skopiowac wiadomosci? (tak/nie):",
        "skip_messages": "Pomijam klonowanie wiadomosci.",
    },
    "ENG": {
        "token_prompt": "Enter Discord token:",
        "fetching": "Fetching servers...",
        "select_server": "Select SOURCE server to clone:",
        "select_target": "Select TARGET server (where to clone):",
        "cloning": "Cloning server",
        "done": "Everything has been cloned.",
        "error": "Error:",
        "invalid": "Invalid choice.",
        "no_servers": "No servers found on this token.",
        "clone_channels": "Cloning channels...",
        "clone_roles": "Cloning roles...",
        "clone_messages": "Sending messages via webhooks...",
        "server_list": "Server list:",
        "connecting": "Connecting to Discord...",
        "connected": "Connected as:",
        "clone_emoji": "Cloning emojis...",
        "press_enter": "Press Enter to continue...",
        "cleaning": "Cleaning target server...",
        "deleting_channels": "Deleting existing channels...",
        "deleting_roles": "Deleting existing roles...",
        "preparing": "Preparing target server...",
        "matching": "Matching channels...",
        "sending": "Sending messages:",
        "webhook_created": "Webhook created:",
        "messages_sent": "messages sent",
        "ask_messages": "Do you want to copy messages? (yes/no):",
        "skip_messages": "Skipping message cloning.",
    }
}

T = None

def save_lang(choice):
    with open(LANG_FILE, "w") as f:
        json.dump({"lang": choice}, f)

def load_lang():
    global T
    if os.path.exists(LANG_FILE):
        with open(LANG_FILE, "r") as f:
            data = json.load(f)
            choice = data.get("lang", "ENG")
            T = lang[choice]
            return choice
    return None

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def print_centered(text, color=W):
    cols = os.get_terminal_size().columns
    lines = text.split("\n")
    for line in lines:
        print(color + line.center(cols) + RS)

def banner():
    return f"""{M1}╔{'═'*50}╗
║{W}DISCORD CLONER × BlazeCode{M1}║
║{R}Najbardziej zaawansowany kloner serwisow{M1}║
╚{'═'*50}╝{RS}"""

def hello_kitty_color():
    return f"""
{W}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢎⠱⠊⡱⠀⠀⠀⠀⠀⠀{R}
{W}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠤⠒⠒⠒⠒⠤⢄⣑⠁⠀⠀⠀⠀⠀⠀⠀⠀{R}
{W}⠀⠀⠀⠀⠀⠀⠀⢀⡤⠒⠝⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠲⢄⡀⠀⠀⠀⠀⠀{R}
{W}⠀⠀⠀⠀⠀⢀⡴⠋⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⢰⣢⠐⡄⠀⠉⠑⠒⠒⠒⣄{R}
{W}⠀⠀⠀⣀⠴⠋⠀⠀⠀⡎⠀⠘⠿⠀⠀⢠⣀⢄⡢⠉⣔⣲⢸⠀⠀⠀⠀⠀⠀⢘{R}
{W}⡠⠒⠉⠀⠀⠀⠀⠀⡰⢅⠫⠭⠝⠀⠀⠀⠀⠀⠀⢀⣀⣤⡋⠙⠢⢄⣀⣀⡠⠊{R}
{W}⢇⠀⠀⠀⠀⠀⢀⠜⠁⠀⠉⡕⠒⠒⠒⠒⠒⠛⠉⠹⡄⣀⠘⡄⠀⠀⠀⠀⠀⠀{R}
{W}⠀⠑⠂⠤⠔⠒⠁⠀⠀⡎⠱⡃⠀⠀⡄⠀⠄⠀⠀⠠⠟⠉⡷⠁⠀⠀⠀⠀⠀⠀{R}
{W}⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⠤⠤⠴⣄⡸⠤⣄⠴⠤⠴⠄⠼⠀⠀⠀⠀⠀⠀⠀⠀{R}"""

def display_interface():
    clear()
    cols = os.get_terminal_size().columns
    print("\n")
    for line in banner().split("\n"):
        print(line.center(cols))
    print("\n")
    for line in hello_kitty_color().split("\n"):
        print(line.center(cols))
    print("\n" + M2 + "─" * cols + RS)

def ask_language():
    global T
    clear()
    cols = os.get_terminal_size().columns
    print("\n")
    for line in banner().split("\n"):
        print(line.center(cols))
    print("\n")
    for line in hello_kitty_color().split("\n"):
        print(line.center(cols))
    print("\n" + M2 + "─" * cols + RS)
    print("\n")
    print_centered(f"{R}[{W}1{R}] {M1}Polski (PL){RS}", M1)
    print_centered(f"{R}[{W}2{R}] {W}English (ENG){RS}", W)
    print("\n")
    while True:
        sys.stdout.write(f"\r{R}DCB ➔ {RS}")
        sys.stdout.flush()
        choice = input().strip().lower()
        if choice == "1" or choice == "pl":
            T = lang["PL"]
            save_lang("PL")
            break
        elif choice == "2" or choice == "eng":
            T = lang["ENG"]
            save_lang("ENG")
            break

class DCBApi:
    def __init__(self, token):
        self.token = token
        self.base = "https://discord.com/api/v10"
        self.headers = {
            "Authorization": token,
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        self.user_id = None
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def test_token(self):
        r = self.session.get(f"{self.base}/users/@me")
        if r.status_code == 200:
            self.user_id = r.json()["id"]
            return True, r.json()
        return False, r.text
    
    def get_guilds(self):
        guilds = []
        after = None
        while True:
            params = {"limit": 200}
            if after:
                params["after"] = after
            r = self.session.get(f"{self.base}/users/@me/guilds", params=params)
            if r.status_code != 200:
                break
            data = r.json()
            if not data:
                break
            guilds.extend(data)
            after = data[-1]["id"]
            if len(data) < 200:
                break
        return guilds
    
    def get_channels(self, guild_id):
        r = self.session.get(f"{self.base}/guilds/{guild_id}/channels")
        if r.status_code == 200:
            return r.json()
        return []
    
    def get_roles(self, guild_id):
        r = self.session.get(f"{self.base}/guilds/{guild_id}/roles")
        if r.status_code == 200:
            return r.json()
        return []
    
    def get_emojis(self, guild_id):
        r = self.session.get(f"{self.base}/guilds/{guild_id}/emojis")
        if r.status_code == 200:
            return r.json()
        return []
    
    def get_messages(self, channel_id, limit=1000):
        messages = []
        before = None
        while len(messages) < limit:
            params = {"limit": 100}
            if before:
                params["before"] = before
            r = self.session.get(f"{self.base}/channels/{channel_id}/messages", params=params)
            if r.status_code != 200:
                break
            data = r.json()
            if not data:
                break
            messages = data + messages
            before = data[0]["id"]
            if len(data) < 100:
                break
        return messages[:limit]
    
    def create_role(self, guild_id, **kwargs):
        data = {}
        for key in ["name", "permissions", "color", "hoist", "mentionable"]:
            if key in kwargs and kwargs[key] is not None:
                data[key] = kwargs[key]
        r = self.session.post(f"{self.base}/guilds/{guild_id}/roles", json=data)
        if r.status_code in [200, 201]:
            return r.json()
        return None
    
    def create_channel(self, guild_id, **kwargs):
        data = {}
        for key in ["name", "type", "parent_id", "position", "topic", "nsfw", "bitrate", "user_limit", "permission_overwrites", "rate_limit_per_user"]:
            if key in kwargs and kwargs[key] is not None:
                data[key] = kwargs[key]
        r = self.session.post(f"{self.base}/guilds/{guild_id}/channels", json=data)
        if r.status_code in [200, 201]:
            return r.json()
        return None
    
    def create_emoji(self, guild_id, name, image_b64):
        r = self.session.post(f"{self.base}/guilds/{guild_id}/emojis", json={"name": name, "image": image_b64})
        if r.status_code in [200, 201]:
            return r.json()
        return None
    
    def create_webhook(self, channel_id, name="DCB"):
        r = self.session.post(f"{self.base}/channels/{channel_id}/webhooks", json={"name": name})
        if r.status_code in [200, 201]:
            return r.json()
        return None
    
    def execute_webhook(self, webhook_id, webhook_token, **kwargs):
        url = f"{self.base}/webhooks/{webhook_id}/{webhook_token}"
        data = {}
        if kwargs.get("content"):
            data["content"] = kwargs["content"]
        if kwargs.get("username"):
            data["username"] = kwargs["username"]
        if kwargs.get("avatar_url"):
            data["avatar_url"] = kwargs["avatar_url"]
        if kwargs.get("embeds"):
            data["embeds"] = kwargs["embeds"]
        if not data:
            return 400
        r = self.session.post(url, json=data)
        
        if r.status_code == 429:
            retry = r.json().get("retry_after", 2)
            time.sleep(retry + 0.5)
            r = self.session.post(url, json=data)
        
        return r.status_code
    
    def modify_guild(self, guild_id, **kwargs):
        data = {}
        for k, v in kwargs.items():
            if v is not None:
                data[k] = v
        if data:
            r = self.session.patch(f"{self.base}/guilds/{guild_id}", json=data)
            return r.status_code
        return 200
    
    def get_guild(self, guild_id):
        r = self.session.get(f"{self.base}/guilds/{guild_id}?with_counts=true")
        if r.status_code == 200:
            return r.json()
        return None
    
    def delete_channel(self, channel_id):
        r = self.session.delete(f"{self.base}/channels/{channel_id}")
        return r.status_code
    
    def delete_role(self, guild_id, role_id):
        r = self.session.delete(f"{self.base}/guilds/{guild_id}/roles/{role_id}")
        return r.status_code

def image_to_base64(url):
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            return "data:image/png;base64," + base64.b64encode(r.content).decode()
    except:
        pass
    return None

def show_guilds_list(guilds, title):
    print()
    print_centered(f"{M1}══ {R}♡{RS} {W}{title}{RS} {R}♡{RS} {M1}══{RS}", M1)
    print()
    for i, g in enumerate(guilds, 1):
        num_color = R if i % 2 == 0 else M1
        text_color = W if i % 2 == 0 else M2
        name = g.get('name', 'Unknown')
        gid = g.get('id', '?')
        perms = int(g.get('permissions', '0'))
        is_admin = (perms & 0x8) == 0x8
        owner = g.get('owner', False)
        admin_tag = ""
        if is_admin or owner:
            admin_tag = f" {R}[ADMIN]{RS}"
        line = f"{num_color}[{W}{i}{num_color}]{RS} {text_color}{name}{RS}  {B}|{RS}  {B}ID:{RS} {W}{gid}{RS}{admin_tag}"
        print_centered(line)
    print()
    print_centered(f"{M2}─" * 40, M2)
    print()

def clone_guild(api, source_id, target_id, T, clone_msgs=True):
    source_guild = api.get_guild(source_id)
    if not source_guild:
        print_centered(f"{R}{T['error']} Cannot fetch source guild{RS}", R)
        return False
    
    source_channels = api.get_channels(source_id)
    source_roles = api.get_roles(source_id)
    source_emojis = api.get_emojis(source_id)
    
    print_centered(f"{M1}Pobrano: {W}{source_guild['name']}{RS} {B}({len(source_channels)} kanalow, {len(source_roles)} rol, {len(source_emojis)} emoji){RS}", M1)
    time.sleep(0.5)
    
    print_centered(f"{R}✦ {W}{T['cleaning']}{RS}", R)
    target_channels = api.get_channels(target_id)
    target_roles = api.get_roles(target_id)
    
    for ch in target_channels:
        try:
            api.delete_channel(ch["id"])
            time.sleep(0.2)
        except:
            pass
    time.sleep(2)
    
    for role in sorted(target_roles, key=lambda r: r.get('position', 0), reverse=True):
        if role["name"] == "@everyone" or role.get("managed", False):
            continue
        try:
            api.delete_role(target_id, role["id"])
            time.sleep(0.2)
        except:
            pass
    time.sleep(1)
    
    print_centered(f"{M1}✦ {W}Ustawiam nazwe, zdjecie, banner...{RS}", M1)
    
    icon_b64 = None
    if source_guild.get("icon"):
        icon_url = f"https://cdn.discordapp.com/icons/{source_id}/{source_guild['icon']}.png?size=256"
        icon_b64 = image_to_base64(icon_url)
    
    banner_b64 = None
    if source_guild.get("banner"):
        banner_url = f"https://cdn.discordapp.com/banners/{source_id}/{source_guild['banner']}.png?size=512"
        banner_b64 = image_to_base64(banner_url)
    
    splash_b64 = None
    if source_guild.get("splash"):
        splash_url = f"https://cdn.discordapp.com/splashes/{source_id}/{source_guild['splash']}.png?size=512"
        splash_b64 = image_to_base64(splash_url)
    
    api.modify_guild(
        target_id,
        name=source_guild["name"],
        icon=icon_b64,
        banner=banner_b64,
        splash=splash_b64,
        description=source_guild.get("description", ""),
        verification_level=source_guild.get("verification_level", 0),
        default_message_notifications=source_guild.get("default_message_notifications", 0),
        explicit_content_filter=source_guild.get("explicit_content_filter", 0),
    )
    time.sleep(1)
    
    print_centered(f"{R}✦ {W}{T['clone_roles']}{RS}", R)
    role_map = {}
    roles_only = [r for r in reversed(source_roles) if r["name"] != "@everyone" and not r.get("managed", False)]
    
    for role in roles_only:
        try:
            new_role = api.create_role(
                target_id,
                name=role["name"],
                permissions=str(role.get("permissions", "0")),
                color=role.get("color", 0),
                hoist=role.get("hoist", False),
                mentionable=role.get("mentionable", False)
            )
            if new_role:
                role_map[role["id"]] = new_role["id"]
            time.sleep(0.3)
        except:
            pass
    time.sleep(1)
    
    print_centered(f"{M2}✦ {W}{T['clone_channels']} - Kategorie{RS}", M2)
    category_map = {}
    categories = [c for c in source_channels if c["type"] == 4]
    
    for cat in categories:
        try:
            overwrites = []
            for ow in cat.get("permission_overwrites", []):
                ow_copy = ow.copy()
                if ow["id"] in role_map:
                    ow_copy["id"] = role_map[ow["id"]]
                overwrites.append(ow_copy)
            
            new_cat = api.create_channel(
                target_id,
                name=cat["name"],
                type=4,
                position=cat.get("position", 0),
                permission_overwrites=overwrites if overwrites else None
            )
            if new_cat:
                category_map[cat["id"]] = new_cat["id"]
            time.sleep(0.3)
        except:
            pass
    
    print_centered(f"{M1}✦ {W}{T['clone_channels']} - Tekstowe{RS}", M1)
    channel_map = {}
    text_channels = [c for c in source_channels if c["type"] == 0]
    
    for ch in text_channels:
        try:
            overwrites = []
            for ow in ch.get("permission_overwrites", []):
                ow_copy = ow.copy()
                if ow["id"] in role_map:
                    ow_copy["id"] = role_map[ow["id"]]
                overwrites.append(ow_copy)
            
            parent_id = None
            if ch.get("parent_id") and ch["parent_id"] in category_map:
                parent_id = category_map[ch["parent_id"]]
            
            new_ch = api.create_channel(
                target_id,
                name=ch["name"],
                type=0,
                parent_id=parent_id,
                position=ch.get("position", 0),
                topic=ch.get("topic", ""),
                nsfw=ch.get("nsfw", False),
                rate_limit_per_user=ch.get("rate_limit_per_user", 0),
                permission_overwrites=overwrites if overwrites else None
            )
            if new_ch:
                channel_map[ch["id"]] = new_ch["id"]
            time.sleep(0.3)
        except:
            pass
    
    print_centered(f"{R2}✦ {W}{T['clone_channels']} - Glosowe{RS}", R2)
    voice_channels = [c for c in source_channels if c["type"] == 2]
    
    for ch in voice_channels:
        try:
            overwrites = []
            for ow in ch.get("permission_overwrites", []):
                ow_copy = ow.copy()
                if ow["id"] in role_map:
                    ow_copy["id"] = role_map[ow["id"]]
                overwrites.append(ow_copy)
            
            parent_id = None
            if ch.get("parent_id") and ch["parent_id"] in category_map:
                parent_id = category_map[ch["parent_id"]]
            
            new_ch = api.create_channel(
                target_id,
                name=ch["name"],
                type=2,
                parent_id=parent_id,
                position=ch.get("position", 0),
                bitrate=ch.get("bitrate", 64000),
                user_limit=ch.get("user_limit", 0),
                permission_overwrites=overwrites if overwrites else None
            )
            if new_ch:
                channel_map[ch["id"]] = new_ch["id"]
            time.sleep(0.3)
        except:
            pass
    
    if source_guild.get("afk_channel_id"):
        for sc in source_channels:
            if sc["id"] == source_guild["afk_channel_id"]:
                for tc in api.get_channels(target_id):
                    if tc["name"] == sc.get("name", ""):
                        api.modify_guild(target_id, afk_channel_id=tc["id"])
                        break
                break
    
    print_centered(f"{M2}✦ {W}{T['clone_emoji']}{RS}", M2)
    for emoji in source_emojis:
        try:
            if not emoji.get("animated", False):
                emoji_url = f"https://cdn.discordapp.com/emojis/{emoji['id']}.png"
                emoji_b64 = image_to_base64(emoji_url)
                if emoji_b64:
                    api.create_emoji(target_id, emoji["name"], emoji_b64)
                    time.sleep(0.5)
        except:
            pass
    
    if not clone_msgs:
        print_centered(f"{B}✦ {W}{T['skip_messages']}{RS}", B)
        time.sleep(1)
        display_interface()
        print()
        print_centered(f"{M1}═" * 35, M1)
        print_centered(f"{R}♡ {M1}{BO}KLONOWANIE ZAKONCZONE!{RS} {R}♡{RS}", R)
        print_centered(f"{M1}═" * 35, M1)
        print_centered(f"{M1}✦ {W}Zrodlo: {R}{source_guild['name']}{RS}", M1)
        print_centered(f"{M1}✦ {W}Cel:    {R}{source_guild['name']}{RS}", M1)
        print_centered(f"{M1}═" * 35, M1)
        print()
        print_centered(f"{B}{T['press_enter']}{RS}", B)
        input()
        return True
    
    print_centered(f"{R}✦ {W}─={T['clone_messages']}=─{RS}", R)
    
    time.sleep(2)
    final_target_channels = api.get_channels(target_id)
    
    print_centered(f"{M1}→ {W}{T['matching']}{RS}", M1)
    
    source_text_channels = [c for c in source_channels if c["type"] == 0]
    target_text_channels = [c for c in final_target_channels if c["type"] == 0]
    
    source_by_name = {c["name"]: c for c in source_text_channels}
    target_by_name = {c["name"]: c for c in target_text_channels}
    
    matched_pairs = []
    for sname, sc in source_by_name.items():
        if sname in target_by_name:
            matched_pairs.append((sc, target_by_name[sname]))
            print_centered(f"{M1}✓ {W}{sname}{RS} {M2}→{RS} {W}{sname}{RS}", M1)
        else:
            for tname, tc in target_by_name.items():
                if sname.lower() in tname.lower() or tname.lower() in sname.lower():
                    matched_pairs.append((sc, tc))
                    print_centered(f"{R}~ {W}{sname}{RS} {R}→{RS} {W}{tname}{RS}", R)
                    break
        time.sleep(0.05)
    
    if not matched_pairs:
        print_centered(f"{R}Nie znaleziono dopasowan, uzywam kolejnosci...{RS}", R)
        for i, sc in enumerate(source_text_channels):
            if i < len(target_text_channels):
                matched_pairs.append((sc, target_text_channels[i]))
    
    print_centered(f"{M1}Znaleziono {W}{len(matched_pairs)}{RS} {M1}par kanalow do klonowania{RS}", M1)
    time.sleep(1)
    
    total_messages = 0
    
    for sc, tc in matched_pairs:
        sc_id = sc["id"]
        tc_id = tc["id"]
        sc_name = sc["name"]
        
        try:
            messages = api.get_messages(sc_id, limit=1000)
            if not messages:
                continue
            
            webhook_data = api.create_webhook(tc_id)
            if not webhook_data:
                continue
            
            wh_id = webhook_data["id"]
            wh_token = webhook_data["token"]
            wh_name = f"DCB-{sc_name[:20]}"
            
            try:
                api.session.patch(
                    f"{api.base}/webhooks/{wh_id}",
                    json={"name": wh_name[:32]}
                )
            except:
                pass
            
            print_centered(f"{M2}→ {W}{T['sending']} {R}{sc_name}{RS} {B}({len(messages)} msg){RS}", M2)
            
            sent = 0
            for i, msg in enumerate(messages):
                try:
                    content = msg.get("content", "")
                    author = msg.get("author", {})
                    username = author.get("username", "Unknown")
                    avatar_hash = author.get("avatar")
                    avatar_url = None
                    if avatar_hash:
                        avatar_url = f"https://cdn.discordapp.com/avatars/{author['id']}/{avatar_hash}.png"
                    
                    embeds_data = msg.get("embeds", [])
                    embeds_to_send = None
                    if embeds_data:
                        clean_embeds = []
                        for e in embeds_data[:5]:
                            clean_embed = {}
                            if e.get("title"):
                                clean_embed["title"] = e["title"]
                            if e.get("description"):
                                clean_embed["description"] = e["description"]
                            if e.get("color"):
                                clean_embed["color"] = e["color"]
                            if e.get("footer"):
                                clean_embed["footer"] = e["footer"]
                            if e.get("image"):
                                clean_embed["image"] = e["image"]
                            if e.get("thumbnail"):
                                clean_embed["thumbnail"] = e["thumbnail"]
                            if e.get("author"):
                                clean_embed["author"] = e["author"]
                            if e.get("fields"):
                                clean_embed["fields"] = e["fields"][:5]
                            if e.get("url"):
                                clean_embed["url"] = e["url"]
                            if e.get("timestamp"):
                                clean_embed["timestamp"] = e["timestamp"]
                            clean_embeds.append(clean_embed)
                        if clean_embeds:
                            embeds_to_send = clean_embeds
                    
                    kwargs = {
                        "content": content[:2000] if content else None,
                        "username": (username[:75] + "...") if len(username) > 78 else username,
                        "avatar_url": avatar_url,
                        "embeds": embeds_to_send,
                    }
                    
                    status = api.execute_webhook(wh_id, wh_token, **kwargs)
                    
                    if status == 429:
                        time.sleep(3)
                        status = api.execute_webhook(wh_id, wh_token, **kwargs)
                    
                    if status in [200, 204]:
                        sent += 1
                    
                    if i % 3 == 0:
                        time.sleep(0.3)
                    else:
                        time.sleep(0.08)
                    
                except:
                    continue
            
            total_messages += sent
            if sent > 0:
                print_centered(f"{M1}✓ {W}{sc_name}{RS} {B}({sent} {T['messages_sent']}){RS}", M1)
            else:
                print_centered(f"{R}✗ {W}{sc_name}{RS} {B}(0 sent){RS}", R)
            
        except Exception as e:
            print_centered(f"{R}{T['error']} {sc_name}: {str(e)[:50]}{RS}", R)
            continue
    
    display_interface()
    print()
    print_centered(f"{M1}═" * 35, M1)
    print_centered(f"{R}♡ {M1}{BO}KLONOWANIE ZAKONCZONE!{RS} {R}♡{RS}", R)
    print_centered(f"{M1}═" * 35, M1)
    print_centered(f"{M1}✦ {W}Wyslano: {R}{total_messages}{RS} {W}wiadomosci{RS}", M1)
    print_centered(f"{M1}✦ {W}Zrodlo: {R}{source_guild['name']}{RS}", M1)
    print_centered(f"{M1}✦ {W}Cel:    {R}{source_guild['name']}{RS}", M1)
    print_centered(f"{M1}═" * 35, M1)
    print()
    print_centered(f"{B}{T['press_enter']}{RS}", B)
    input()
    
    return True

def main():
    global T
    
    saved = load_lang()
    if not saved:
        ask_language()
    
    display_interface()
    print()
    print_centered(f"{R}✦ {M1}{T['token_prompt']}{RS} {R}✦{RS}", R)
    print()
    sys.stdout.write(f"\r{R}DCB ➔ {RS}")
    sys.stdout.flush()
    token = input().strip()
    
    if not token:
        print_centered(f"{R}{T['error']} No token.{RS}", R)
        print_centered(f"{B}{T['press_enter']}{RS}", B)
        input()
        return
    
    api = DCBApi(token)
    
    display_interface()
    print_centered(f"{R}✦ {M1}{T['connecting']}{RS} {R}✦{RS}", R)
    
    success, user_data = api.test_token()
    if not success:
        print_centered(f"{R}{T['error']} Invalid token.{RS}", R)
        print_centered(f"{B}{T['press_enter']}{RS}", B)
        input()
        return
    
    username = user_data.get('username', 'Unknown')
    print_centered(f"{M1}✓ {W}{T['connected']} {R}{username}{RS}", M1)
    time.sleep(1)
    
    display_interface()
    print_centered(f"{M1}✦ {W}{T['fetching']}{RS} {M1}✦{RS}", M1)
    guilds = api.get_guilds()
    
    if not guilds:
        display_interface()
        print_centered(f"{R}{T['no_servers']}{RS}", R)
        print_centered(f"{B}{T['press_enter']}{RS}", B)
        input()
        return
    
    display_interface()
    show_guilds_list(guilds, T['server_list'])
    
    while True:
        try:
            sys.stdout.write(f"\r{R}DCB ➔ {RS}")
            sys.stdout.flush()
            choice = input().strip()
            idx = int(choice) - 1
            if 0 <= idx < len(guilds):
                source_guild = guilds[idx]
                break
            else:
                print_centered(f"{R}{T['invalid']}{RS}", R)
        except:
            print_centered(f"{R}{T['invalid']}{RS}", R)
    
    display_interface()
    show_guilds_list(guilds, T['select_target'])
    print_centered(f"{B}(Mozesz wybrac ten sam serwer - nadpisze wszystko){RS}", B)
    print()
    
    while True:
        try:
            sys.stdout.write(f"\r{R}DCB ➔ {RS}")
            sys.stdout.flush()
            choice = input().strip()
            idx = int(choice) - 1
            if 0 <= idx < len(guilds):
                target_guild = guilds[idx]
                break
            else:
                print_centered(f"{R}{T['invalid']}{RS}", R)
        except:
            print_centered(f"{R}{T['invalid']}{RS}", R)
    
    display_interface()
    print()
    print_centered(f"{R}✦ {M1}{T['ask_messages']}{RS} {R}✦{RS}", R)
    print()
    sys.stdout.write(f"\r{R}DCB ➔ {RS}")
    sys.stdout.flush()
    odp = input().strip().lower()
    
    clone_msgs = True
    if odp in ("nie", "no", "n", "0", "false"):
        clone_msgs = False
    
    display_interface()
    print()
    print_centered(f"{R}♡ {M1}Zrodlo: {W}{source_guild['name']} {B}({source_guild['id']}){RS}", M1)
    print_centered(f"{R}♡ {M1}Cel:   {W}{target_guild['name']} {B}({target_guild['id']}){RS}", M1)
    print()
    print_centered(f"{R}✦ {W}{T['cloning']}...{RS}", R)
    print()
    
    clone_guild(api, source_guild["id"], target_guild["id"], T, clone_msgs=clone_msgs)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear()
        print()
        print_centered(f"{R}DCB - Shutting down...{RS}", R)
        sys.exit(0)
    except Exception as e:
        clear()
        print()
        print_centered(f"{R}FATAL ERROR:{RS}", R)
        print_centered(f"{W}{str(e)}{RS}", W)
        print_centered(f"{B}{traceback.format_exc()[:300]}{RS}", B)
        print()
        print_centered(f"{B}Press Enter...{RS}", B)
        input()
