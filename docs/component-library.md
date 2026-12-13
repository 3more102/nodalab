# Biblioteca de componentes de NODALAB

## Comparación de cobertura

| Referencia | Qué aporta | Estado en NODALAB |
| --- | --- | --- |
| [Multisim y Ultiboard](https://knowledge.ni.com/KnowledgeArticleDetails?id=kA03q000000YH7qCAG&l=en-US) | El gestor enlaza símbolo, modelo SPICE y huella física | NODALAB vincula las referencias del catálogo con modelos y pads numerados. Falta un asistente general para mapear modelos externos a símbolos y huellas arbitrarios. |
| [Proteus](https://www.labcenter.com/faq/) | Más de 10 000 piezas incluidas y búsqueda web con importación de símbolos y huellas | La búsqueda de NODALAB funciona localmente por categoría. Las entradas analógicas incluyen variantes que comparten un modelo. Una huella importada por sí sola no aporta simulación. |
| [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/LTspice-simulator.html) | Componentes con número de parte y modelos de fabricante para análisis analógico | Catálogo propio de semiconductores y sensores con modelos nominales. Faltan comparadores analógicos y referencias de precisión. |
| [Qucs-S](https://qucs-s-help.readthedocs.io/en/latest/overview/interface-overview.html) y [ngspice](https://ngspice.sourceforge.io/modelparams.html) | Modelos SPICE externos y componentes seleccionados según el motor compatible | Intercambio básico de netlists. NODALAB reconoce los diodos de esta biblioteca por nombre. La importación admite un subconjunto de modelos D, BJT y MOSFET. |
| [CircuitJS](https://www.falstad.com/circuit/about.html) | Modelos de Zener, termistor, fotoresistor y motor DC | Zener y termistores incorporados. La LDR permite ajustar la iluminación. Los motores siguen pendientes. |

## Sensores resistivos configurables

En **Sensores**, selecciona un modelo y haz doble clic sobre el símbolo colocado. La resistencia equivalente se actualiza al editar los campos. Los valores iniciales son ejemplos de calibración. Para un componente concreto, ajústalos con su ficha técnica.

| Modelo | Estímulo | Cálculo |
| --- | --- | --- |
| [LDR](https://make.cs.umass.edu/uc/photoresistor.html) | Iluminancia E en lux | R₁₀ × (E/10)⁻ᵞ, limitada por la resistencia en oscuridad. A 0 lx se usa ese límite. |
| [NTC](https://www.murata.com/en-eu/products/thermistor/ntc/overview/basic/characteristic) | Temperatura T en °C | R₂₅ × exp[B × (1/(T + 273,15) − 1/298,15)] |
| [PTC lineal](https://www.ti.com/lit/ml/slyp705/slyp705.pdf) | Temperatura T en °C | R₂₅ × [1 + α × 10⁻⁶ × (T − 25)], con α en ppm/K |
| [Galga extensométrica](https://www.ni.com/docs/en-US/bundle/ni-daqmx-net-framework-api-ref/page/nationalinstruments-daqmx-aichannel-straingagegagefactor.html) | Deformación ε en µε | R₀ × (1 + GF × ε × 10⁻⁶). La compresión usa valores negativos. |
| [FSR](https://www.interlinkelectronics.com/downloads/integration-guides/fsr-400-series-integration-guide.pdf) | Fuerza F en N | R₁ × F⁻ⁿ, limitada por la resistencia sin carga. Es una aproximación para fuerzas intermedias. |
| [PTC de conmutación](https://www.tdk-electronics.tdk.com/download/408374/d78540dfe0589d2bd90cabef477c90b9/pdf-general-technical-information.pdf) | Temperatura en °C | Interpolación cúbica suave del logaritmo de R entre los límites frío y caliente. Se ajustan el centro y el ancho de la transición. |
| [Shunt](https://www.vishay.com/en/applications/automotive/diesel_ecuandfuelinjectordrivers/electrical_waterheaterpump/current_sensing/) | Temperatura en °C | Modelo lineal con resistencia de referencia en mΩ y coeficiente en ppm/K. Se usan dos terminales. |

### Estímulos y autocalentamiento

En el diálogo de propiedades, elige **Escalón**, **Rampa** o **Senoidal**. Indica el objetivo en las unidades del sensor. El retardo precede al cambio. La senoide empieza en el valor inicial, alcanza el objetivo a medio período y vuelve al inicio al completar el ciclo. La respuesta de primer orden suaviza el estímulo con la constante de tiempo τ.

Para el NTC configurable, los PTC y el shunt, activa **Autocalentamiento**. La temperatura introducida representa el ambiente. El PTC de conmutación activa esta opción por defecto. El modelo aproxima la [respuesta térmica de primer orden](https://www.murata.com/en-us/products/thermistor/ntc/overview/basic/characteristic) mediante τ dT/dt = Tₐ + θP − T. θ se expresa en K/W y P = V²/R usa la última solución aceptada. El motor conserva el estado entre bloques de simulación, limita el paso a τ/20 y vuelve al estado inicial al reiniciar. El panel indica si la temperatura supera 125 °C. En ese caso la resistencia se evalúa en el límite de calibración.

Los perfiles actúan en el análisis transitorio analógico. DC, AC y la exportación SPICE básica usan la resistencia inicial. Se omiten la histéresis, el daño por sobrecarga y el acoplamiento térmico entre piezas. Los ejemplos ilustran el modelo sin validar un dispositivo físico. La lista de materiales identifica la calibración y las huellas son genéricas. Comprueba el paso físico del componente o conecta el sensor externo mediante dos cables.

## Modelos añadidos

| Componentes | Huella PCB | Referencia de parámetros y patillaje |
| --- | --- | --- |
| 1N4148 | DO-35 axial | [Vishay 1N4148](https://www.vishay.com/docs/81857/1n4148.pdf) |
| 7805, 7806, 7808, 7809, 7812, 7815, 7818 y 7824 | TO-220 | [ST L78](https://www.st.com/resource/en/datasheet/l78.pdf) |
| 1N4001–1N4007 | DO-41 axial | [Vishay 1N4001–1N4007](https://www.vishay.com/docs/88503/1n4001.pdf) |
| BAT54 | SOT-23, pin 2 sin conexión | [Nexperia BAT54](https://assets.nexperia.com/documents/data-sheet/BAT54.pdf) |
| SS14 | SMA / DO-214AC | [Vishay SS14](https://www.vishay.com/docs/88746/ss12.pdf) |
| 1N4728A–1N4761A | DO-41 axial | [onsemi, valores al punto de prueba](https://www.onsemi.com/pdf/datasheet/1n4736at-d.pdf), [Vishay, serie completa](https://www.vishay.com/docs/85816/1n4728a.pdf) |
| NTCLE100E3103JB0 y NTCLE100E3104JB0 | Radial de 2,54 mm | [Vishay NTCLE100E3](https://www.vishay.com/docs/29049/ntcle100.pdf) |
| BC547B y BC557B | TO-92 | [onsemi NPN](https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf), [onsemi PNP](https://www.onsemi.com/pdf/datasheet/bc556b-d.pdf) |
| BC846 y BC856 (A/B), BC847, BC848, BC857 y BC858 (A/B/C) | SOT-23 | [Nexperia NPN](https://assets.nexperia.com/documents/data-sheet/BC847X_SER.pdf), [Nexperia PNP](https://www.nexperia.com/products/bipolar-transistors/general-purpose-and-low-vcesat-bipolar-transistors/single-bipolar-transistors/single-bipolar-transistors-100-v/serie/bc856-bc857-bc858) |

Los diodos usan ajustes nominales de conducción directa con resistencia serie. Los 34 Zener también aproximan la ruptura inversa con la tensión, corriente y resistencia dinámica del punto de prueba. Los modelos omiten capacitancia de unión, recuperación inversa, variación con temperatura y límites de potencia. Para un Zener, la exportación SPICE aproxima el punto de prueba con `BV` e `IBV`, por lo que la curva completa puede diferir. [Modelo de diodo de ngspice](https://ngspice.sourceforge.io/docs/ngspice-manual.pdf)

Los NTC usan la ecuación beta con temperatura editable y condición de potencia de medición despreciable. Al exportar a SPICE, se representan por su resistencia a la temperatura configurada. Los BJT reutilizan el modelo de conducción existente con ganancia representativa de grupo A, B o C. La ganancia real y el comportamiento dinámico pueden variar con la corriente, la temperatura y el fabricante.

Los 1N400x comparten el ajuste directo y omiten los límites de tensión inversa. Los 78xx comparten una caída mínima aproximada de 2 V y un consumo de 6 mA. Los cambios de grupo de los BJT modifican la ganancia, sin imponer los límites de tensión de cada familia. Las huellas SMD genéricas requieren cotejo dimensional con el fabricante.
