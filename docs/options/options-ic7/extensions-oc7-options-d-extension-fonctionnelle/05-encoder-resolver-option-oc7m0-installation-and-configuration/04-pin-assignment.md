# 5.4 Pin Assignment

The Plug detect feature, which monitors that pins 11 and 13 are connected, detects the unintentional disconnection of the plug connector.

**NOTICE**

If the Plug detect connection is missing while the interface is activated (parameter 9.4.3 Interface Configuration for Device 1 ≠ “Disabled”), the drive generates a fault.

l The fault is generated only when switching to closed-loop operation, not when selecting an encoder.

l The plug connector is delivered without a connection between pin 11 and 13.

**Table 10: Pin Assignment and Function for Encoder/Resolver Option OC7M0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numbering</strong></th><th><strong>Functions</strong></th><th><strong>Numbering</strong></th><th><strong>Functions</strong></th></tr>
<tr><td>1</td><td>Resolver Excitation -</td><td>2</td><td>Resolver Excitation +</td></tr>
<tr><td>3</td><td>GND</td><td>4</td><td>Ch. D- (TTL, RS-485, HIPERFACE DSL®)</td></tr>
<tr><td>5</td><td>GND</td><td>6</td><td>Ch. D+ (TTL, RS-485, HIPERFACE DSL®)</td></tr>
<tr><td>7</td><td>Encoder Supply Sensor -</td><td>8</td><td>Ch. Z- (TTL, HTL, RS-485, R-)</td></tr>
<tr><td>9</td><td>Encoder Supply Sensor +</td><td>10</td><td>Ch. Z+ (TTL, HTL, RS-485, R+)</td></tr>
<tr><td>11</td><td>Plug Detect - (GND)</td><td>12</td><td>Ch. B- (TTL, HTL, RS-485, Analog B-)</td></tr>
<tr><td>13</td><td>Plug Detect +</td><td>14</td><td>Ch. B+ (TTL, HTL, RS-485, Analog B+)</td></tr>
<tr><td>15</td><td>Encoder Supply - (GND)</td><td>16</td><td>Ch. A- (TTL, HTL, RS-485, Analog A-)</td></tr>
<tr><td>17</td><td>Encoder Supply +</td><td>18</td><td>Ch. A+ (TTL, HTL, RS-485, Analog A+)</td></tr>
</table>
</div>
