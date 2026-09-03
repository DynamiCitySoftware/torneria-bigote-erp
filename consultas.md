## 📋 Guía de Preguntas Clave para el Relevamiento

### 1. El Flujo de Trabajo y los Estados (Workflow)

* **¿El ciclo de vida tiene más paradas?** Nosotros pusimos *Borrador ➔ En Revisión ➔ Aprobado/Rechazado*. ¿Existe el estado "Observado" o "Con Correcciones" donde el arquitecto puede volver a subir un plano modificado sin que el trámite muera definitivamente?
* **¿Qué pasa cuando se rechaza?** ¿Se archiva permanentemente y el arquitecto tiene que pagar y empezar un visado desde cero, o se le da un plazo para subsanar los errores?

### 2. Datos Clave del Visado (Campos de la DB)

* **¿Qué datos identifican a la obra?** Además del arquitecto y la fecha, ¿necesitamos registrar la ubicación (Dirección/Localidad), el número de padrón/catastro, o los metros cuadrados ($m^2$) del proyecto?
* **¿Hay escala de tasas?** ¿El costo del visado depende del tipo de obra (Vivienda, Comercio, Industria) o de los metros cuadrados? (Esto te dirá si necesitás un modelo relacional con las tarifas del colegio).

### 3. Roles, Permisos y Visibilidad (Seguridad)

* **¿Quién puede ver qué?** ¿Un arquitecto puede ver los visados de sus colegas, o es estrictamente confidencial y solo ve los suyos? (Esto define las *Record Rules* de Odoo).
* **¿Hay co-autores?** ¿Un visado pertenece a un único arquitecto, o pueden presentar un proyecto entre dos o más profesionales en conjunto? (Si la respuesta es "sí, se puede de a dos", tu campo `arquitecto_id` tiene que pasar de un `Many2one` a un `Many2many`).

### 4. Reglas de Negocio y Validaciones (Los "Frenos de Mano")

* **¿Qué documentos son obligatorios para pasar a revisión?** ¿Se puede mandar a revisar solo con el comprobante de pago, o el plano es mandatorio?
* **¿Quién audita los documentos?** ¿Una sola persona aprueba todo el visado en bloque, o un técnico revisa los planos y otra persona del área contable revisa las tasas de pago?

### 5. El Destino del Hash y el QR (Integraciones)

* **¿Qué validez legal tiene el QR?** Cuando el visado se aprueba, ¿qué información debería escupir el QR si un inspector de la municipalidad lo escanea en la calle? (Ej: Nombre del arquitecto, $m^2$, y enlace de verificación).
* **¿El colegio emite un certificado?** Al aprobarse, ¿el sistema tiene que generar un PDF oficial (Reporte de Odoo) con el sello del colegio y el QR incrustado para que el arquitecto lo descargue?

---

## 💡 Consejo de Mentor para la Reunión

> 🦖 **El peligro del "Efecto Monstruo":** > Los usuarios expertos suelen querer que el sistema haga de todo desde el día uno (auditorías automáticas, firmas biométricas, notificaciones por WhatsApp).
> **Tu misión en la reunión es definir el MVP (Producto Mínimo Viable).** Trata de cerrar primero el flujo feliz: cómo se carga un visado normal, cómo se aprueba y cómo se resguarda el documento. Lo complejo se deja para una Fase 2.

---

De todas estas secciones, ¿hay alguna en particular (como la gestión de las firmas, los roles de los usuarios o el cálculo de las tasas del colegio) que presientas que va a ser la más compleja o crítica para el éxito del proyecto?