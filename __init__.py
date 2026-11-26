from modloader import modast, modinfo
from modloader.modclass import Mod, loadable_mod

@loadable_mod
class AWSWMod(Mod):
    name = "The Last Runner"
    version = "v1.08"
    author = "Honza"
    dependencies = ["MagmaLink", "Kolsavdur Core Mod"]

    def mod_load(self):
        ml = modinfo.get_mod("MagmaLink").import_ml() #Checks if MagmaLink is installed

        #Searches for Anna's last encounter, checks the line in which it will hook to during Anna's good ending and hooks the mod if Lorem 3 is played and Remy received the PDA during Chapter 3
        ml.find_label("anna5") \
            .search_say("Both of us were seemingly unharmed, and by the time Reza was reloading his gun, Anna was already up again and running towards him", depth=800) \
            .hook_to("tld_day1", return_link=False, condition="lorem3unplayed==False and c4libraryavailable==False")


    def mod_complete(self):
        pass
