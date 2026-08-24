import numpy as np
import pandas as pd
import fsps
import matplotlib.pyplot as plt
from astropy import units as u, constants as cc
from hyperion.model import ModelOutput
from multiprocessing import Pool
from functools import partial
import tqdm

def parallel_ssp_calc(i,df,wav,sp):
    return 1

def process_deleted_sed(rtout_path,nproc = 8,imf_type=1):

    # 1 is chabrier
    # 2 is kroupa

    try:
        m = ModelOutput(rtout_path)
        wave_pd,lum_pd = m.get_sed(inclination=0,aperture=0)
    except:
        print('not a valid SED')
        return 0

    local_file_name = rtout_path.split('/')[-1]
    snap_str = local_file_name.split('snap')[1].split('.')[0]
    gal_num = local_file_name.split('galaxy')[1].split('.')[0]

    pd_csv_path = rtout_path.split('.rtout.sed')[0]+'.starRemovalData.csv'
    print()
    print('snap str:',snap_str)
    print('gnum:',gal_num)
    print('csv path:',pd_csv_path)

    sp = fsps.StellarPopulation(zcontinuous = 1)
    sp.params["imf_type"] = imf_type
    removal_data = pd.read_csv(pd_csv_path)
    
    wave_fsps = []
    sed_fsps = []
    
    if(len(removal_data['star_metalFSPS'])==0):
        wave_fsps, dummy_var = sp.get_spectrum(zmet = 1,tage = 1,peraa=True)
        wave_fsps = (wave_fsps * u.AA).to('um').value
        sed_fsps = wave_fsps * 0.
        print('no stars')
    else:
        star_zmet = np.array(removal_data['star_metalFSPS'])
        star_age = np.array(removal_data['star_age'])*u.Gyr
        star_mass = (np.array(removal_data['star_mass'])*u.g).to(u.solMass).value

        print(f'Processing {len(star_zmet)} stars:')

    for i in tqdm.tqdm(range(len(removal_data['star_metalFSPS']))):
        ssp_wave,ssp_sed = sp.get_spectrum(zmet = star_zmet[i],tage = star_age[i].value,peraa=True)
        
        ssp_wave = ssp_wave * u.AA
        ssp_sed = (ssp_sed*u.solLum/u.AA)
        #print(sp.stellar_mass)
        if(len(wave_fsps) == 0):
            wave_fsps = ssp_wave.to('um').value
            sed_fsps = (ssp_wave*ssp_sed).to('erg/s').value*star_mass[i]/sp.stellar_mass
        else:
            sed_fsps += ((ssp_wave*ssp_sed).to('erg/s').value*star_mass[i]/sp.stellar_mass)
    
    pd_lum_interp = np.interp(wave_pd,wave_fsps,sed_fsps)

    save_path =  rtout_path.split('.rtout.sed')[0] +'.removedStarsSED.npz'
    np.savez(save_path,wave_fsps = wave_fsps, sed_fsps = sed_fsps, interp_sed_fsps = pd_lum_interp)
    
    #return wave_fsps,sed_fsps,pd_lum_interp
