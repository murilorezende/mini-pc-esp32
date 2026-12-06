# Mini PC ESP32 - carregador.
# Os modulos ficam pre-compilados (.mpy) para economizar memoria:
#   hw.mpy       display, botoes e som
#   pc.mpy       area de trabalho
#   kbd.mpy      teclado na tela
#   app_term.mpy terminal Python
#   app_calc.mpy calculadora
#   app_sys.mpy  sistema e teste dos botoes
#   app_clima.mpy temperatura e umidade (sensor DHT no GPIO 18)
#   app_notas.mpy bloco de notas (arquivos na pasta notas/)
#   app_piano.mpy piano no buzzer, com gravacao
#   app_timer.mpy cronometro e contagem regressiva
#   jogos.mpy    os 7 jogos
import pc
pc.main()
