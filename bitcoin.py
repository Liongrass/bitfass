# Modules
import asyncio
import logging
from bitcoinrpc import BitcoinRPC
import json

# Functions and variables
from screens import make_infoscreen
from var import rpc_host, rpc_user, rpc_passwd

logging.debug(rpc_host, rpc_user, rpc_passwd)

prevblockhash = 0

async def getlastblock():
	logging.debug(rpc_host, rpc_user)
	async with BitcoinRPC.from_config(rpc_host, (rpc_user, rpc_passwd)) as rpc:
		logging.debug(rpc)
		global prevblockhash
		blockhash = await rpc.getbestblockhash()
		if blockhash != prevblockhash:
			logging.info("New Block Found")
			logging.info(blockhash)
			prevblockhash = blockhash
			await getbitcoininfo(blockhash)

async def getbitcoininfo(blockhash):
	async with BitcoinRPC.from_config(rpc_host, (rpc_user, rpc_passwd)) as rpc:
		block = await rpc.getblockheader(blockhash)
		logging.info(block)

		blockstats = await rpc.getblockstats(blockhash)
		logging.info(blockstats)

		network = await rpc.getnetworkinfo()
		logging.info(network)

		mempool = await rpc.getmempoolinfo()
		logging.info(mempool)

		await rpc.aclose()
		make_infoscreen(block, blockstats, network, mempool)