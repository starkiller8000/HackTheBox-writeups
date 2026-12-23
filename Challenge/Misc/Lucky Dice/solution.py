import re
from pwn import *

io = process(['python3', './challenge.py']) # Change to remote('IP', PORT) for a remote CTF
io.recvuntil(b'> ')
io.sendline(b'1')
while True:
    try:
        data = io.recvuntil(b'> ').decode()
        print(data, end='')

        players = re.findall(r'Player (\d+): ([\d\s]+)',data)

        if not players:
            break

        best_player = None
        highest_score = -1

        for player_num, rolls_str in players:
            score = sum(int(x) for x in rolls_str.split())
            if score >= highest_score:
                highest_score = score
                best_player = player_num

        print(best_player)
        io.sendline(best_player.encode())
    except EOFError:
        print(io.recvall().decode())
        break