# Import the api
from mcpi_addons.minecraft import Minecraft
# Initialize the api (MCPI must be open and in a world at
this time)
mc = Minecraft.create()

mc.postToChat(“Hello World!”)

mc.setBlocks(x, y, z, x + width, y + height, z +
length, <block ID>)

