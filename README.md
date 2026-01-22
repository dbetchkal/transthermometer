# transthermometer
A python and raspberry pi based transect thermometer platform

Goals:
>As we transit an area over a certain period of time, we can trace temperature using a `MPL3115A2` I2C Barometric Pressure/Alttude/Temperature sensor $(p,z_p,T)$. <br>

>Simultaneously, a `PA1616D` GPS sensor will trace 3-dimensional position $(x,y,z)$. <br>

>The 7 spatiotemporal inputs ${x,y,z,t,p,z_p,T}$ are logged via raspberry $\pi$. <br>

>Measurements will be logged in a database; access'd via `.ssh`? <br>

>Easy pathway from query results $\rightarrow$ map products. <br>

>Robust packaging/attachment, 12V cigar-plug adaptive power, re-buildable/resilient wiring through hatch seal. <br>

>Engaging fun / co-builds / revealing neat things about the atmospheric boundary layer when mountains are a factor / upscaling with [NOAA's High-Resolution Rapid Refresh model](https://github.com/blaylockbk/Herbie)?

# requirements
## Transthermoment API
- python 3.13
- sqlite3
- python `uv` for package/dependency control [Install uv](https://docs.astral.sh/uv/getting-started/installation/)
See `transthermometer_api/README.md` for `uv` installation instructions
