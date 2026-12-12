from pathlib import Path
import platform
import os

components = {
    'WM': {
        'AWM': 'awesome',
        'bspwm': 'bspwm',
        'Hyprland': 'hypr',
        'i3': 'i3',
        'Mango': 'mango',
        'Niri': 'niri',
        'Qtile': 'qtile',
        'Sway': 'sway'
    },

    'Launcher' : {
        'Fuzzel': 'fuzzel',
        'Rofi': 'rofi',
        'Wofi': 'wofi',
        'ULauncher': 'ulauncher'
    },

    'Terminal' : {
        'Alacritty': 'alacritty',
        'Foot': 'foot',
        'Kitty': 'kitty',
        'Konsole': 'konsolerc'
    },

    'Status_bar' : {
        'Mangobar': 'mangobar',
        'Waybar': 'waybar'
    },

    'Shell' : {
        'Bash': '.bashrc',
        'Fish': 'fish',
        'Zsh': '.zshrc'
    }
}


Distro_info = platform.freedesktop_os_release()
Interface = os.getenv('XDG_SESSION_TYPE')
config_dir = Path.home() / '.config' 
found = False

print(f'''
██████╗░██╗░█████╗░██╗███╗░░██╗░██████╗░  ░█████╗░██╗░░░██╗██████╗░██╗████████╗
██╔══██╗██║██╔══██╗██║████╗░██║██╔════╝░  ██╔══██╗██║░░░██║██╔══██╗██║╚══██╔══╝
██████╔╝██║██║░░╚═╝██║██╔██╗██║██║░░██╗░  ███████║██║░░░██║██║░░██║██║░░░██║░░░
██╔══██╗██║██║░░██╗██║██║╚████║██║░░╚██╗  ██╔══██║██║░░░██║██║░░██║██║░░░██║░░░
██║░░██║██║╚█████╔╝██║██║░╚███║╚██████╔╝  ██║░░██║╚██████╔╝██████╔╝██║░░░██║░░░
╚═╝░░╚═╝╚═╝░╚════╝░╚═╝╚═╝░░╚══╝░╚═════╝░  ╚═╝░░╚═╝░╚═════╝░╚═════╝░╚═╝░░░╚═╝░░░''')
print(f'OS: {Distro_info['NAME']}')
print(f'Session: {Interface}')
print('===============================================')
for category in components:
    print(f'[{category}]')
    for name, path in components[category].items():
        if name == 'Bash' or name == 'Zsh':
            fullpath = Path.home() / path 
            if fullpath.is_file():
                found = True
                print(f'{name}: {fullpath}')
        elif name == 'Konsole':
            fullpath = config_dir / path
            if fullpath.is_file():
                found = True
                print(f'{name}: {fullpath}')
        else:
            fullpath = config_dir / path
            if fullpath.is_dir():
                found = True
                print(f'{name}: {fullpath}')
if found == False:
    print('No known directory/config file found.')

print('''
░█████╗░██╗░░░██╗██████╗░██╗████████╗  ░█████╗░░█████╗░███╗░░░███╗██████╗░██╗░░░░░███████╗████████╗███████╗██████╗░░░░
██╔══██╗██║░░░██║██╔══██╗██║╚══██╔══╝  ██╔══██╗██╔══██╗████╗░████║██╔══██╗██║░░░░░██╔════╝╚══██╔══╝██╔════╝██╔══██╗░░░
███████║██║░░░██║██║░░██║██║░░░██║░░░  ██║░░╚═╝██║░░██║██╔████╔██║██████╔╝██║░░░░░█████╗░░░░░██║░░░█████╗░░██║░░██║░░░
██╔══██║██║░░░██║██║░░██║██║░░░██║░░░  ██║░░██╗██║░░██║██║╚██╔╝██║██╔═══╝░██║░░░░░██╔══╝░░░░░██║░░░██╔══╝░░██║░░██║░░░
██║░░██║╚██████╔╝██████╔╝██║░░░██║░░░  ╚█████╔╝╚█████╔╝██║░╚═╝░██║██║░░░░░███████╗███████╗░░░██║░░░███████╗██████╔╝██╗
╚═╝░░╚═╝░╚═════╝░╚═════╝░╚═╝░░░╚═╝░░░  ░╚════╝░░╚════╝░╚═╝░░░░░╚═╝╚═╝░░░░░╚══════╝╚══════╝░░░╚═╝░░░╚══════╝╚═════╝░╚═╝''')