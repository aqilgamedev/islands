import alltile.basicube as basicube
import alltile.workbench as bench
import alltile.stone as stt
import alltile.furnaces as af
import alltile.turret as tt
import alltile.miner as miners
import alltile.cannon as cannon
import missilesystems.radar as radar
import missilesystems.rocketsilo as rocketsilo
from  missilesystems.missilepartsmakers import *
from dronesystem import drones,vault

AllPlace =  {
    "box":basicube.Cube,

    "stone miner": miners.StoneMiner,
    "electric miner":miners.ElectricMiner,
    "bench":bench.WorkBench,
    "stone":stt.Stone,
    "stone furnace":af.StoneFurnace,


    "gun turret":tt.turret,
    "foundry":af.Foundry,
    "arc furnace":af.Arcfurnace,

    "cannon":cannon.Cannon,
    "radar":radar.Radarblock,
    "rocketsilo":rocketsilo.RocketSilo,
    "rocketfactory":StructureAssembly,
    "FuelMaker":FuelMaker,
    "Guidance":Guidance,
    "drone_loader":drones.DronePortLoader,
    "drone_unloader":drones.DronePortUnloader,
    "vault":vault.Vault,
}
#REQUIREMENTs
#set tile name
#set ow n name as self.nam = ""