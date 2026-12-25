import argparse
import ipaddress
import sys


def info(red):
    r = ipaddress.IPv4Network(red, strict=False)
    if r.prefixlen >= 31:
        primera, ultima, hosts = r[0], r[-1], r.num_addresses
    else:
        primera, ultima, hosts = r[1], r[-2], r.num_addresses - 2
    return {
        "Red": str(r),
        "Máscara": str(r.netmask),
        "Wildcard": str(r.hostmask),
        "Primer host": str(primera),
        "Último host": str(ultima),
        "Broadcast": str(r.broadcast_address),
        "Hosts": hosts,
    }


def prefijo_para(hosts):
    if hosts < 1:
        raise ValueError("La cantidad de hosts tiene que ser 1 o más")
    bits = 2
    while 2 ** bits - 2 < hosts:
        bits += 1
    if bits > 32:
        raise ValueError("Son demasiados hosts para IPv4")
    return 32 - bits


def vlsm(red, pedidos):
    base = ipaddress.IPv4Network(red, strict=False)
    actual = int(base.network_address)
    fin = int(base.broadcast_address)
    resultado = []
    # de mayor a menor, así cada bloque queda alineado
    for nombre, hosts in sorted(pedidos, key=lambda p: p[1], reverse=True):
        subred = ipaddress.IPv4Network((actual, prefijo_para(hosts)))
        if int(subred.broadcast_address) > fin:
            raise ValueError(f"No queda espacio en {base} para {nombre} ({hosts} hosts)")
        resultado.append((nombre, hosts, subred))
        actual = int(subred.broadcast_address) + 1
    return resultado


def leer_pedido(texto):
    nombre, separador, hosts = texto.partition("=")
    if not separador or not hosts.isdigit():
        raise argparse.ArgumentTypeError(f"'{texto}' no sirve, usa nombre=hosts")
    return nombre, int(hosts)


def main():
    p = argparse.ArgumentParser(description="Calculadora de subredes IPv4")
    sub = p.add_subparsers(dest="accion", required=True)
    i = sub.add_parser("info", help="datos de una red")
    i.add_argument("red")
    v = sub.add_parser("vlsm", help="divide una red según los hosts de cada área")
    v.add_argument("red")
    v.add_argument("pedidos", nargs="+", type=leer_pedido, metavar="nombre=hosts")
    args = p.parse_args()

    try:
        if args.accion == "info":
            for clave, valor in info(args.red).items():
                print(f"{clave:<12} {valor}")
        else:
            filas = vlsm(args.red, args.pedidos)
            print(f"{'Área':<15} {'Pide':>5} {'Caben':>6}  {'Subred':<19} Rango de hosts")
            for nombre, hosts, subred in filas:
                caben = subred.num_addresses - 2
                print(f"{nombre:<15} {hosts:>5} {caben:>6}  {str(subred):<19} {subred[1]} - {subred[-2]}")
    except ValueError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
