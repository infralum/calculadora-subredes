# Calculadora de subredes

Programa de consola en Python para calcular subredes IPv4 y repartir una red con VLSM según los hosts que necesita cada área.

No necesita instalar librerías.

## Uso

Datos de una red:

```
python subredes.py info 192.168.1.77/26
```

Dividir una red con VLSM:

```
python subredes.py vlsm 192.168.10.0/24 Ventas=100 TI=20 Enlace=2
```

```
Área             Pide  Caben  Subred              Rango de hosts
Ventas            100    126  192.168.10.0/25     192.168.10.1 - 192.168.10.126
TI                 20     30  192.168.10.128/27   192.168.10.129 - 192.168.10.158
Enlace              2      2  192.168.10.160/30   192.168.10.161 - 192.168.10.162
```

Si los hosts no caben en la red, avisa qué área quedó afuera.

## Pruebas

```
python -m unittest
```
