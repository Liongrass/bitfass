# bitfass
Show Bitcoin and Lightning network information on an e-ink display connected to a pi

[Display: 3.52in 3-color e-ink](https://www.waveshare.com/3.52inch-e-paper-hat-b.htm?sku=28811)

## Enable Display

`sudo raspi-config`
`Select Interfacing Options -> SPI -> Yes to enable the SPI interface`

Restart the pi:

`sudo reboot now`



pip install dotenv
bitcoinrpc
httpx
orjson
schedule


Information to get:

BLOCKS:
- blockhash
- height
- time
- difficulty
- ntxns
- weight

- Block height (`getblockchaininfo`)
- Difficulty (`getdifficulty`)
- Incoming/Outgoing connections (`getnetworkinfo`)
- Mempool size (tx, bytes, fees) (`getmempoolinfo`)

- Fees (`estimaterawfee 1`)
- Uptime (`uptime`)
