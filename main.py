import random
import pyqrcode 
import png

detalleCompras = [[],[],[],[],[],[]]

def menuOpciones():
  print ("¿Que accion desea realizar?")
  print ("* 1) Registrar Pedidos")
  print ("* 2) Mostrar Pedidos")
  print ("* 3) Mostrar detalle de un pedido")
  print ("* 4) Eliminar pedido")
  print ("* 5) Salir del sistema")
  return int(input("Ingrese una opcion: "))


def ingresarPedido():
  print("Ingresar los datos del cliente")
  nombre=input("Nombre: ")
  apellido=input("Apellido: ")
  telefono=input("Telefono: ")
  direccion=input("Direccion: ")
  detalleCompras[0].append(nombre)
  detalleCompras[1].append(apellido)
  detalleCompras[2].append(telefono)
  detalleCompras[3].append(direccion)
  detalleCompras[4].append(random.randrange(1000, 9999))

  print ("seleccione el paquete ofimatico a contratar: ")
  print ("1) Opcion 1: PC + Monitor = $500")
  print ("2) Opcion 2: PC + Monitor 4K = $2000")
  print ("3) Opcion 3: Laptop UltraProIA = $1500")
  print ("4) Opcion 4: Worstation servidor = $3000")
  opcion= int(input("Ingrese la opcion: "))
  if opcion==1:
    detalleCompras[5].append(500+(0.15*500))
  elif opcion==2:
    detalleCompras[5].append(2000+(0.15*2000))
  elif opcion==3:
    detalleCompras[5].append(1500+(0.15*1500))
  elif opcion==4:
    detalleCompras[5].append(3000+(0.15*3000))
  print ("Pedido registrado exitosamente")


def mostrarPedido(i):
  print("Datos Del Cliente")
  print ("* Nombre: ", detalleCompras[0][i])
  print ("* Apellido: ",  detalleCompras[1][i])
  print ("* Telefono: ",  detalleCompras[2][i])
  print("* Direccion: ",  detalleCompras[3][i])
  print("Codigo de pedido: ",  detalleCompras[4][i])
  print("*Total a pagar con IVA: ",  detalleCompras[5][i])

def mostrarPedidos():
  if len(detalleCompras[0])==0:
    print("No hay pedidos registrados")
    return
  else:
    print("lista pedidos")
    for c in range(len(detalleCompras[0])):
      mostrarPedido(c)

def mostrardetallePedido():
  if len(detalleCompras[0])==0: 
    print("No hay pedidos registrados")
    return
  else: 
    codigo = int(input("Ingrese le codigo del pedido: "))
    if codigo in detalleCompras[4]:
      codigoIndex = detalleCompras[4].index(codigo)
      mostrarPedido(codigoIndex)
      pagoQRPichincha(codigoIndex)
    else: 
      print("El codigo ingresado no existe")
    


def eliminarPedido():
  codigo= int(input("Ingrese le codigo del pedido: "))
  if codigo in detalleCompras[4]:
    codigoIndex = detalleCompras[4].index(codigo)
    for f in range(len(detalleCompras[0])):
      detalleCompras[f].pop(codigoIndex)

    print("Pedido eliminado exitosamente")
  
  else:
    print("El codigo ingresado no existe ")



def pagoQRPichincha(i):
  textPago= f"Datos del pago\n *Codigo del pedido : {detalleCompras[4][i]}\n *Pago final: {detalleCompras[5][i]}\n" #genera un texto
  
  codigoqr= pyqrcode.create(textPago)   #codigo con los datos del texto
  nombreArchivo= "CodigoQr.png"     #nombre del archivo
  codigoqr.png(nombreArchivo, scale=8)  #tamaño de la imagen 
  print("Codigo QR generado exitosamente")


def main():
  print (" BIENVENIDO A TECHWORDL")
  opcion = menuOpciones()
  while opcion!=5:
    if opcion==1:
      ingresarPedido()
      
    elif opcion == 2:
      mostrarPedidos()
    elif opcion == 3:
      mostrardetallePedido()
    elif opcion==4:
      eliminarPedido()
    opcion = menuOpciones()
  print("Gracias por usar el sistema")
    

main()