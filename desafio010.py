metros = float(input('Digite um valor em metros: '))
cm = metros * 100
mm = metros * 1000
km = metros / 1000
hm = metros / 100
dam = metros / 10
print('O valor em centímetros é {}cm, o valor em milímetros é {}mm, o valor em quilômetros é {}km, o valor em hectômetros é {}hm e o valor em decâmetros é {}dam.'.format(cm, mm, km, hm, dam))