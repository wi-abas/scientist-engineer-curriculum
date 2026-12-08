import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

BASIC = html.escape('''// Arduino-style: read a sensor, drive an LED with PWM
const int SENSOR = A0, LED = 9;
void setup() { pinMode(LED, OUTPUT); Serial.begin(115200); }
void loop() {
  int raw = analogRead(SENSOR);          // 10-bit: 0..1023
  analogWrite(LED, raw / 4);             // 8-bit PWM duty
  Serial.println(raw * 5.0 / 1023.0);    // volts
  delay(10);
}''')

NONBLOCK = html.escape('''unsigned long lastSample = 0, lastBlink = 0;
bool ledOn = false;
void loop() {
  unsigned long now = millis();          // ms since start, never blocks
  if (now - lastSample >= 10) {          // task 1: every 10 ms
    lastSample = now;
    readSensor();
  }
  if (now - lastBlink >= 500) {          // task 2: every 500 ms
    lastBlink = now;
    ledOn = !ledOn;
    digitalWrite(13, ledOn);
  }
  checkButton();                         // task 3: as often as possible
}''')

add('d9-17', 'Core', r'''
<p>An insulin pump must read its sensors at exact intervals, drive a tiny motor by precise amounts, respond to a button within milliseconds, talk to a phone, and run for a week on a small battery. A laptop could do the arithmetic a million times over, but it could not promise to respond within a millisecond every time, and its battery would last hours. The job goes instead to a <b>microcontroller</b>: a small computer on one chip, costing a dollar or two, with its memory and input–output hardware built in, running one program forever. Microcontrollers are the brains of robots, instruments, wearables and most electronic products. This lesson explains how they connect software to the physical world and why embedded programs are structured as they are.</p>

<h2>Core ideas</h2>
<p>Almost every embedded program has the same shape: set up the hardware once, then loop forever, reading inputs and updating outputs, with timers and interrupts handling anything that cannot wait. The figure shows that structure.</p>

<h3>1. What is on the chip</h3>
<p>A processor core (8-bit AVR, 32-bit ARM Cortex-M, RISC-V; ESP32 adds Wi-Fi), flash memory for the program (kilobytes to a few megabytes), RAM for variables (kilobytes), and <b>peripherals</b>: digital input–output pins (GPIO), analog-to-digital converters (ADC), timers, PWM generators, serial interfaces (UART, SPI, I²C, USB, CAN) and DMA. Popular boards: Arduino, STM32 Nucleo, ESP32, Raspberry Pi Pico. (A Raspberry Pi proper is a Linux computer, not a microcontroller.)</p>
<p>How does software flip a physical pin? Each peripheral's control and data <b>registers</b> appear at fixed memory addresses. Writing a 1 to bit 5 of the address that holds an output port's data register drives pin 5 to the supply voltage; reading an ADC result register returns the last conversion. To the processor these are just memory writes and reads, which is why the arrangement is called <b>memory-mapped I/O</b>. Vendor libraries (a "HAL") wrap these registers in friendlier functions.</p>

<h3>2. The programming model</h3>
<p>Programs are usually in C or C++ (also MicroPython or Rust). There is no operating system to return to, so <code>main</code> never ends:</p>
<pre><code>''' + BASIC + r'''</code></pre>
<p>A 10-bit ADC divides its reference voltage into $2^{10}=1024$ steps, so a reading of 512 on a 5 V reference means about 2.5 V.</p>

<h3>3. Why <code>delay()</code> is a trap, and what to do instead</h3>
<p>The code above spends almost all its time inside <code>delay(10)</code>, doing nothing. That is fine for one task, but a second task (blink an LED every 500 ms, watch a button) cannot run while the processor is stuck waiting. The fix is to never block: check the clock and run each task when its time has come.</p>
<pre><code>''' + NONBLOCK + r'''</code></pre>
<p>Each pass through <code>loop()</code> takes microseconds, so all three tasks appear to run at once. Organising each task as a small <b>state machine</b> (what am I doing now, what event moves me on) extends the idea to complex behaviour. When there are many tasks with different priorities, a real-time operating system (RTOS) such as FreeRTOS or Zephyr schedules them for you.</p>

<h3>4. Interrupts: responding immediately</h3>
<p>Checking a pin in the loop (polling) may miss a pulse shorter than one pass. An <b>interrupt</b> lets hardware events, such as a pin changing, a timer expiring or a byte arriving, pause the main program, run a short function (the interrupt service routine, ISR), then resume exactly where it left off, typically within a microsecond. Rules: keep ISRs short (set a flag or store a value, do the work in the main loop); declare shared variables <code>volatile</code> so the compiler rereads them from memory every time; and protect multi-byte shared values. On an 8-bit chip, reading a 16-bit counter takes two instructions; if the ISR updates it between them, you get the high byte of the new value and the low byte of the old one, a reading that can be wrong by 255. Briefly disabling interrupts while copying it prevents this.</p>

<h3>5. Timers and PWM</h3>
<p>A hardware <b>timer</b> is a counter clocked from the system clock through a prescaler (a divider). When it reaches a set value it can fire an interrupt and restart, giving exact periodic events independent of what the software is doing: ideal for a 1 kHz control loop. The same counter generates <b>PWM</b> in hardware: the output goes high at zero and low when the count passes a compare value, so the duty cycle is compare/top. Frequency is $f=\frac{f_{clk}}{\text{prescaler}\times(\text{top}+1)}$. Timers can also capture the count at an input edge to measure frequency or pulse width precisely. <b>DMA</b> (direct memory access) moves data between peripherals and memory without the CPU, so an ADC can fill a buffer while the processor computes.</p>

<h3>6. Communication buses</h3>
<ul><li><b>UART</b>: two wires (transmit, receive), no shared clock; both sides agree on a bit rate (baud). Each byte is framed by a start and stop bit, so 10 bits per byte.</li>
<li><b>I²C</b>: two wires shared by many devices, each with an address; slow (100–400 kHz typically) but economical, ideal for sensors.</li>
<li><b>SPI</b>: a clock, data in, data out and one select line per device; tens of MHz, for displays, SD cards and fast ADCs.</li>
<li><b>CAN</b>: robust differential bus with built-in priority and error checking, for vehicles and robots. <b>USB</b> for computers.</li></ul>

<h3>7. Power, debugging and robustness</h3>
<p>Battery devices spend most of their time in <b>sleep modes</b> drawing microamps, waking on a timer or interrupt to do a burst of work. Average current, not active current, sets battery life. For debugging: serial prints, a spare LED, a logic analyser on the buses, an oscilloscope on the signals, and a hardware debugger (SWD or JTAG) that sets breakpoints and inspects memory on the running chip. A <b>watchdog timer</b> resets the chip if the software stops "patting" it within a set time, recovering automatically from a hang.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: setting a PWM frequency</b>
<p>A 16 MHz chip's timer uses prescaler 8 and counts to top = 1999. PWM frequency? Compare value for 25% duty?</p>
<p>$f=\frac{16\times10^6}{8\times2000}=1000$ Hz. Duty 25% needs compare $=0.25\times2000=500$.</p></div>
<div class="ex"><b>Example 2: battery life of a sensor node</b>
<p>A node sleeps at 3 µA and wakes once a second for 10 ms at 10 mA. Life on a 220 mAh coin cell?</p>
<p>Average $=3\text{ µA}+10\text{ mA}\times\frac{10}{1000}=0.003+0.1=0.103$ mA. Life $=220/0.103\approx2140$ hours, about 89 days. The active bursts dominate: waking every 10 s instead would give about 23 months (before self-discharge).</p></div>
<div class="ex"><b>Example 3: how long does a message take?</b>
<p>Sending 100 bytes over UART at 115,200 baud?</p>
<p>$100\times10=1000$ bits; $1000/115{,}200=8.7$ ms. A control loop running at 1 kHz cannot wait for that inside each cycle; use an interrupt- or DMA-driven transmit buffer.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Blocking with <code>delay()</code></b> when several things must happen.</li>
<li><b>Doing slow work (printing, floating-point maths) inside an ISR.</b></li>
<li><b>Forgetting <code>volatile</code></b> or atomic access for variables shared with interrupts.</li>
<li><b>Driving motors or relays straight from a pin</b> instead of through a driver.</li>
<li><b>Estimating battery life from active current</b> rather than the time-weighted average.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does "memory-mapped I/O" mean, and how does it let C code control a pin?</li>
<li>Why does a non-blocking loop let several tasks run together?</li>
<li>Why should an ISR be short?</li>
<li>How does a hardware timer generate PWM?</li>
<li>When would you choose I²C over SPI?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 12-bit ADC with 3.3 V reference reads 1241. Voltage?</p><details><summary>Show solution</summary><p>$1241\times3.3/4096=1.00$ V.</p></details></div>
<div class="prob"><p>A 48 MHz timer with prescaler 1 should give 20 kHz PWM. What top value?</p><details><summary>Show solution</summary><p>$48\times10^6/(20\times10^3)=2400$ counts, so top $=2399$.</p></details></div>
<div class="prob"><p>An ISR increments a 16-bit counter on an 8-bit chip, and the main loop reads it occasionally. What can go wrong and how do you fix it?</p><details><summary>Show solution</summary><p>The interrupt may fire between reading the two bytes, giving a torn value. Disable interrupts briefly while copying, or read twice until two reads agree.</p></details></div>
<div class="prob"><p>A device draws 5 mA for 50 ms every 5 s and sleeps at 2 µA otherwise. Average current?</p><details><summary>Show solution</summary><p>$5\times0.01+0.002=0.052$ mA.</p></details></div>
<div class="prob"><p>Ten temperature sensors and an OLED display must connect with as few pins as possible. Which bus?</p><details><summary>Show solution</summary><p>I²C: two wires shared by all, each device with its own address (check for address clashes).</p></details></div>
<div class="prob"><p>Why add a watchdog timer to a remote weather station?</p><details><summary>Show solution</summary><p>If a bug or electrical glitch hangs the firmware, the watchdog resets the chip automatically, avoiding a trip to the site.</p></details></div>
</div>
''', ['d9-16', 'd6-6'])
