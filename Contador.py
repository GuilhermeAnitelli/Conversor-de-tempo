# Importação
import PySimpleGUI as sg

# Tema
sg.theme("DarkBlue14")

# Layout da janela
layout = [
    [sg.Text("⏰ Conversor de Segundos", font=("Helvetica", 18, "bold"), justification="center", expand_x=True)],
    [sg.Text("Digite o tempo em segundos:", font=("Helvetica", 12))],
    [sg.Input(key="-SEGUNDOS-", size=(20,1), font=("Helvetica", 12))],
    [sg.Button("Converter", size=(12,1), button_color=("white", "#007BFF"), font=("Helvetica", 12, "bold")),
     sg.Button("Sair", size=(12,1), button_color=("white", "#DC3545"), font=("Helvetica", 12, "bold"))],
    [sg.Text("", size=(40,3), key="-RESULTADO-", font=("Helvetica", 12), text_color="#00FF00", justification="center")]
]

# Janela
window = sg.Window("Conversor de Segundos", layout, element_justification="center", finalize=True)

# Eventos em loop
while True:
    event, values = window.read()
    
    if event in (sg.WINDOW_CLOSED, "Sair"):
        break
    
    if event == "Converter":
        try:
            segundos_totais = int(values["-SEGUNDOS-"])
            
            # Calculando
            horas = segundos_totais // 3600
            resto = segundos_totais % 3600
            minutos = resto // 60
            segundos = resto % 60
            
            # Resultado
            window["-RESULTADO-"].update(
                f"{segundos_totais} segundos equivalem a:\n"
                f"{horas} hora(s), {minutos} minuto(s) e {segundos} segundo(s)"
            )
        except ValueError:
            window["-RESULTADO-"].update("⚠️ Digite apenas números inteiros!", text_color="red")

# Fim
window.close()
