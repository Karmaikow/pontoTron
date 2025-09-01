import pyautogui as pg
import time
import random
import calendar
import datetime
import argparse

YEAR = 2025
MONTH = 8
PAUSA_ENTRE_CAMPOS = (0.05, 0.15)
ROW_TABS = 3
week_map = ['SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SAB', 'DOM']

# Intervalos padrão (pode mudar aqui ou via argumentos)
MANHA_RANGE = ("07:55", "08:30")        # Entrada manhã
TARDE_SAIDA_RANGE = ("16:50", "17:00")  # Saída tarde

def parse_hhmm(s: str):
    h, m = s.split(":")
    return int(h) * 60 + int(m)

def random_hhmm(start_hhmm: str, end_hhmm: str):
    start = parse_hhmm(start_hhmm)
    end = parse_hhmm(end_hhmm)
    m = random.randint(start, end)
    return f"{m//60:02d}:{m%60:02d}"

def rand_manha():
    return random_hhmm(*MANHA_RANGE)

def rand_tarde_saida():
    return random_hhmm(*TARDE_SAIDA_RANGE)

def pausa():
    time.sleep(random.uniform(*PAUSA_ENTRE_CAMPOS))

def main():
    global YEAR, MONTH, MANHA_RANGE, TARDE_SAIDA_RANGE

    parser = argparse.ArgumentParser(description="Preenche tabela de ponto.")
    parser.add_argument("--ano", type=int, default=YEAR)
    parser.add_argument("--mes", type=int, default=MONTH)
    parser.add_argument("--manha", type=str, help="Intervalo entrada manhã ex: 08:02-08:06")
    parser.add_argument("--saida-tarde", type=str, help="Intervalo saída tarde ex: 16:58-17:05")
    args = parser.parse_args()

    YEAR = args.ano
    MONTH = args.mes
    if args.manha:
        a, b = args.manha.split("-")
        MANHA_RANGE = (a, b)
    if args.saida_tarde:
        a, b = args.saida_tarde.split("-")
        TARDE_SAIDA_RANGE = (a, b)

    last_day = calendar.monthrange(YEAR, MONTH)[1]
    print(f"Iniciando em 5s... Foco na célula DATA do dia 01. Mês {MONTH:02d}/{YEAR}.")
    print(f"Entrada manhã: {MANHA_RANGE[0]}-{MANHA_RANGE[1]} | Saída tarde: {TARDE_SAIDA_RANGE[0]}-{TARDE_SAIDA_RANGE[1]}")
    time.sleep(5)

    for day in range(1, last_day + 1):
        weekday = datetime.date(YEAR, MONTH, day).weekday()
        abbrev = week_map[weekday]

        pg.typewrite(f"{day:02d}"); pausa(); pg.press('tab')
        pg.typewrite(abbrev); pausa(); pg.press('tab')

        if weekday >= 5:  # SAB/DOM: horários com "-"
            for i in range(4):
                pg.typewrite("-"); pausa()
                if i < 3:
                    pg.press('tab')
            pg.press('tab'); pausa()  # JUSTIFICATIVA
            pg.press('tab'); pausa()  # ABONO
            for _ in range(ROW_TABS - 2):
                pg.press('tab'); pausa()
            continue

        pg.typewrite(rand_manha()); pausa(); pg.press('tab')
        pg.typewrite("12:00"); pausa(); pg.press('tab')
        pg.typewrite("13:00"); pausa(); pg.press('tab')
        pg.typewrite(rand_tarde_saida()); pausa()
        pg.press('tab'); pausa()  # JUSTIFICATIVA
        pg.press('tab'); pausa()  # ABONO
        for _ in range(ROW_TABS - 2):
            pg.press('tab'); pausa()

    print("Concluído.")

if __name__ == "__main__":
    main()