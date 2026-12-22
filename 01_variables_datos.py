nombre_cliente = input("Nombre del cliente: ")
nombre_servicio = input("Nombre del servicio: ")
cantidad = int(input("Cantidad solicitada: "))
precio_unitario = float(input("Precio en U$D: "))
envio_prioritario = input("Envio prioritario (si/no): ").lower().strip()

subtotal = cantidad * precio_unitario

impuesto_iva = subtotal * 0.15

total_final = subtotal + impuesto_iva

es_envio_prioritario = (envio_prioritario == "si") or (envio_prioritario == "sí")


# --- IMPRESION DEL RESULTADO ---
print("\n" + "=" * 45)
print("        RESUMEN DE COTIZACION/FICHA               ")
print("=" * 45)
print(f"Cliente:                 {nombre_cliente}")
print(f"Servicio:                {nombre_servicio}")
print(f"Cantidad:                {cantidad}")
print(f"Precio unitario:         ${precio_unitario:.2f}") # :.2f para mostrar dos decimales
print(f"Cliente:                 {nombre_cliente}")
print("-" * 45)
print(f"Subtotal:                {subtotal}")
print(f"IVA(15%):                {impuesto_iva}")
print(f"TOTAL FINAL:             ${total_final}")
print("-" * 45)
print(f"Envio prioritario:       {es_envio_prioritario}")






