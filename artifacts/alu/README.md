# ALU de 8 bits · Resultados de NODALAB

Abre **alu.gds** en Silicio para ver la implementación corregida de SG13G2. layout.png muestra la vista del editor. Usa **gates.json** en el banco de pruebas SystemVerilog y **drc.json** y **lvs.json** en la verificación ASIC. Las tres configuraciones se probaron en este equipo. Las instrucciones de reconstrucción se encuentran en [example/README.md](example/README.md).

## Comparación con Tiny Tapeout

Se usó [el GDS público](https://dgarciag44.github.io/ttihp-verilog-ALU/tinytapeout.gds) del [proyecto de dgarciag44](https://github.com/dgarciag44/ttihp-verilog-ALU/tree/f16b721dd9a04deb83a1848d20bc76e64e359baa). El flujo local usa NODALAB, Yosys, OpenROAD y KLayout. No se ejecutó OpenLane localmente. Se comparó geometría con el archivo publicado sin suponer que su revisión Git o sus restricciones coincidan con las locales.

| GDS | Celdas | Flip-flops | Suma de áreas de celdas en µm² | Diferencia |
|---|---:|---:|---:|---:|
| original/reference.gds publicado | 275 | 16 | 3487,2768 | — |
| original/6_final.gds con RTL original | 327 | 16 | 3721,3344 | +6,71 % |
| alu.gds corregido con protección | 336 | 16 | 3483,6480 | −0,10 % |

Los tres bloques miden 202,08 × 154,98 µm. Se suma el rectángulo de la capa 189/4 de las instancias directas SG13G2, excluyendo relleno, desacoplo y taps. Para repetir ejecuta `python example/compare.py original/reference.gds original/6_final.gds alu.gds` con klayout.db. Área similar no demuestra equivalencia. No hay referencia pública de potencia o tiempos comparable en el material analizado.

## Pruebas funcionales

El banco cocotb original pasó 1/1 tanto sobre el RTL original como sobre la netlist corregida. En ambos casos leyó 0. El banco escribe bits constantes en lugar de los patrones anunciados y solo exige un resultado no negativo. El banco propio carga 0xAA y 0x55 y exige 0xFF en suma, entre otras comprobaciones.

Con los ocho códigos y todos los pares de operandos se detectaron 25 135 fallos de suma y 25 135 de resta. Por ejemplo, 1 + 1 daba 18. El acarreo de grupo original combinaba todas las generaciones sin exigir propagación. La corrección pasó los 524 288 vectores, la prueba SAT del núcleo y 6144 comprobaciones serie tanto en RTL como en la netlist. La simulación de puertas es funcional, sin SDF. Los registros se encuentran en reports/functional.log, proof.log, final-gl.log, test.log y coco-gl.log.

## Implementación

Antes de las protecciones, el perfil area redujo el área de 3650,57 a 3362,08 µm² y la potencia estimada de 110,545 a 100,651 µW frente al perfil base. El margen de preparación mejoró de 14,4584 a 14,6006 ns. Véase reports/ppa.json.

En la implementación final SG13G2 se estimaron 101,376 µW. Las infracciones del ruteador pasaron de 92 a 58, 46 y 0. No hubo desbordamiento global. Se reemplazó relleno ficticio de Metal2 y Metal3. DRC principal, máximo, densidad y antena dieron cero. LVS estricto coincidió con el CDL físico que incluye desacoplos. LVS compara con la implementación exportada, no prueba la función lógica. El GDS final es alu.gds. ODB, DEF y SPEF son anteriores al cambio del relleno. El banco serie y los análisis estáticos son comprobaciones independientes.

| Modo | Rápida setup / hold (ns) | Típica setup / hold (ns) | Lenta setup / hold (ns) |
|---|---:|---:|---:|
| Datos | 15,219 / 0,208 | 14,814 / 0,311 | 14,141 / 0,498 |
| Banderas | 15,112 / 0,208 | 14,650 / 0,311 | 13,866 / 0,498 |
| Desplazamiento | 15,453 / 0,208 | 15,170 / 0,311 | 14,691 / 0,498 |

Reloj local de 20 ns y retardos de entrada y salida de 2 ns. Se usaron 1,32 V a −40 °C, 1,20 V a 25 °C y 1,08 V a 125 °C. Los resultados corresponden a las rutas restringidas por alu.sdc, con RC nominal. No representan una frecuencia máxima ni calificación física.

En sky130hd/ se incluye una segunda implementación del núcleo corregido, sin las protecciones específicas de IHP y con dimensiones automáticas. Se obtuvo GDS y SPEF, 0 errores del ruteador y márgenes nominales de 13,546 y 0,508 ns. Quedan pendientes la verificación de fundición y LVS para esa tecnología.

Como prueba separada de Monte Carlo se simuló el inversor de reports/inverter.spice con PSP103 y mos_tt_stat, 1,2 V, 27 °C. En 32 semillas el retardo de caída fue 9,529 ± 0,607 ps y el de subida 14,565 ± 0,672 ps (media y desviación muestral). La primera semilla se repitió para comprobar reproducibilidad y se contabilizó una vez. En la vista poslayout selecciona TT_STAT. Se muestra la primera traza y el CSV contiene todas las muestras. No se estimó rendimiento de fabricación de la ALU.
