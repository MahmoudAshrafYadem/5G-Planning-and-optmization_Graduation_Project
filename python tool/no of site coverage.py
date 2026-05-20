import math

Bandwidth=80e6

antenna_confiquration=int(input("please choose antenna confiquration: 1-64T64R AAU  2-32T32R AAU 3-16T16R AAU 4-8T8R RRU 5-4TR4 \n"))
CQI=int(input('please enter channel_quality_indecato no:\n'))
f=float(input('please choose frequency: 0.8 - 1.8 - 2.1 - 2.6 - 3.5 - 4.5 - 28 \n'))
area=int(input('please enter area environment no :1-dense_urban  2-urban  3-sub_urban  4-rural\n '))
follige_loss_type=int(input('please choose foligue loss type no: 1-space_tree  2-dense_tree  3-2_tree  4-3_tree 5-typical follige loss\n'))
LOS_NLOS=int(input('please choose LOS_NLOS: 1-LOS  2-NLOS \n'))
Senario=int(input('please enter environment senario:1-uma 2-umi \n')) 
area_size=float(input('please enter area size: \n'))
antenna_type=int(input('please enter antenna type: 1-directive  2-omni\n'))

#EIRP
match antenna_confiquration:
    case 1:
        print('C-band/2.6 GHz 64T64R AAU')
        gnb_max_power=83
        antenna_gain=10
        beamforming_gain=14
        cable_loss=0
    case 2:
        print('C-band/2.6 GHz 32T32R AAU')
        gnb_max_power=53
        antenna_gain=12
        beamforming_gain=12
        cable_loss=0
    case 3:
        print('C-band/2.6 GHz 16T16R AAU')
        gnb_max_power=53  
        antenna_gain=15
        beamforming_gain=9
        cable_loss=0  
    case 4:
        print('C-band/2.6 GHz 8T8R RRU')
        gnb_max_power=53.8
        antenna_gain=16
        beamforming_gain=5
        cable_loss=5
    case 5:
        print('mm Wave4TR4')
        gnb_max_power=34
        antenna_gain=23
        beamforming_gain=3
        cable_loss=0

EIRP= gnb_max_power+antenna_gain-cable_loss
print('EIRP= '+ str(EIRP)+ ' dB')

 #user equpment antenna gain

UE_antenna_gain=0 #int(input('please enter user equipment antenna gain: '))
print('UE_antenna_gain= ' +str(UE_antenna_gain)+' dB')

#user equipment thermal noise power

UE_Thermal_noise_power=-173.8+10*math.log10(Bandwidth)
print('UE thermal noise power= '+str(UE_Thermal_noise_power)+' dBm')


#user equipment noise fiquer
UE_noise_figure=7
print('UE_noise_figure: '+str(UE_noise_figure)+(' dB'))

#UE_demodulation_threshold_SINR 
match CQI:
    case 1:
        sinr=-6.7
        modulation_order='QPSK'
        code_rate=0.076
    case 2:
        sinr=-4.7
        modulation_order='QPSK'
        code_rate=0.12
    case 3:
        sinr=-2.3
        modulation_order='QPSK'
        code_rate=0.19
    case 4:
        sinr=0.2
        modulation_order='QPSK'
        code_rate=0.3
    case 5:
        sinr=2.4
        modulation_order='QPSK'
        code_rate=0.44
    case 6:
        sinr=4.3
        modulation_order='QPSK'
        code_rate=0.59
    case 7:
        sinr=5.9
        modulation_order='16QAM'
        code_rate=0.37
    case 8:
        sinr=8.1
        modulation_order='16QAM'
        code_rate=0.48
    case 9:
        sinr=10.3
        modulation_order='16QAM'
        code_rate=0.6
    case 10:
        sinr=11.7
        modulation_order='64QAM'
        code_rate=0.45
    case 11:
        sinr=14.1
        modulation_order='64QAM'
        code_rate=0.55
    case 12:
        sinr=16.3
        modulation_order='64QAM'
        code_rate=0.65
    case 13:
        sinr=18.7
        modulation_order='64QAM'
        code_rate=0.75
    case 14:
        sinr=21
        modulation_order='64QAM'
        code_rate=0.85
    case 15:
        sinr=22.7
        modulation_order='64QAM'
        code_rate=0.93
UE_demodulation_threshold_SINR=sinr
print('UE_demodulation_threshold_SINR= '+str(UE_demodulation_threshold_SINR)+' dB')

#reciver sesitivity

Receiver_Sensitivity = UE_Thermal_noise_power+UE_noise_figure+UE_demodulation_threshold_SINR
print('Receiver_Sensitivity= '+str(Receiver_Sensitivity)+' dB')

#losses and margins

match f:
    case .8:
        if area==1:
            penetration_loss=18
        elif area==2:
            penetration_loss=14
        elif area==3:
            penetration_loss=10
        elif area==4:
            penetration_loss=7
            
    case 1.8:
        if area==1:
            penetration_loss=21
        elif area==2:
            penetration_loss=17
        elif area==3:
            penetration_loss=13
        elif area==4:
            penetration_loss=10
    case 2.1:
        if area==1:
            penetration_loss=22
        elif area==2:
            penetration_loss=18
        elif area==3:
            penetration_loss=14
        elif area==4:
            penetration_loss=11
    case 2.6:
        if area==1:
            penetration_loss=23
        elif area==2:
            penetration_loss=19
        elif area==3:
            penetration_loss=15
        elif area==4:
            penetration_loss=12
    case 3.5:
        if area==1:
            penetration_loss=26
        elif area==2:
            penetration_loss=22
        elif area==3:
            penetration_loss=18
        elif area==4:
            penetration_loss=15
    case 4.5:
        if area==1:
            penetration_loss=28
        elif area==2:
            penetration_loss=24
        elif area==3:
            penetration_loss=20
        elif area==4:
            penetration_loss=17
    case 28:
        if area==1:
            penetration_loss=38
        elif area==2:
            penetration_loss=34
        elif area==3:
            penetration_loss=30
        elif area==4:
            penetration_loss=27

print('penetration loss= '+str(penetration_loss)+' dB')

#follige loss


match follige_loss_type :
    case 1:
        if f==3.5:
            foliage_loss=7.5
        else:
            foliage_loss=8
    case 2:
        if f==3.5:
            foliage_loss=8.5
        else:
            foliage_loss=15
    case 3:
        if f==3.5:
            foliage_loss=11
        else:
            foliage_loss=19
    case 4:
        if f==3.5:
            foliage_loss=19.5
        else:
            foliage_loss=24
    case 5:
        if f==3.5:
            foliage_loss=11
        else:
            foliage_loss=17

print('foliage loss= '+str(foliage_loss)+' dB')

#body loss

if f==3.5:
    body_block_loss=3
else:
    body_block_loss=15
print('body loss= '+str(body_block_loss)+' dB')

#total loss
Losses= penetration_loss + foliage_loss + body_block_loss         
    
print('losses= '+str(Losses)+' dB')    

#interference margin
if f==3.5:
    interference_margin=6
else:
    interference_margin=1
print('interference margin= '+str(interference_margin)+' dB')

#rain margin
if f==3.5:
    rain_margin=0
else:
    rain_margin=3
print('rain margin= '+str(rain_margin)+' dB')

#slow fading margin of 95% covarage

match LOS_NLOS:
    case 1:
        slow_fading_margin=4.16
    case 2:
        slow_fading_margin=5.6

print('slow_fading_margin= '+str(slow_fading_margin)+' dB')
#total margins
Margins = interference_margin + rain_margin + slow_fading_margin
print('Margins= '+str(Margins)+' dB')

#PL
PL=EIRP-Losses-Margins+UE_antenna_gain-Receiver_Sensitivity
print('MAX Allowable path loss= '+str(PL)+' dB')

#calculating no of sites
def TR_3GPP_38901(Senario,LOS_NLOS,PL,f,h_BS,h_UT):
    #uma Los
    match Senario:
        case 1:
            match  LOS_NLOS:
                case 1:
                     d_BP=4*(h_BS-1)*(h_UT-1)*(f*1e9/math.physconst("LightSpeed"))
                     d_3D=10**((PL-28-20*math.log10(f))/22)
                     d_2D=math.sqrt(d_3D**2-(h_BS-h_UT)**2)
                     if d_2D>d_BP:
                        d_3D=10**((PL-28-20*math.log10(f)+9*math.log10(d_BP**2+(h_BS-h_UT)**2))/40)
                     d_UMa_LOS=d_3D
                     return(d_UMa_LOS)
                case 2:
                    d_3D=10**((PL-13.54-20*math.log10(f)+0.6*(h_UT-1.5))/39.08)
                    d_UMa_NLOS=d_3D
                    return(d_UMa_NLOS)
        case 2:
             match LOS_NLOS:
                 case 1:
                    d_BP=4*(h_BS-1)*(h_UT-1)*(f*1e9/math.physconst("LightSpeed"))
                    d_3D=10**((PL-32.4-20*math.log10(f))/21)
                    d_2D=math.sqrt(d_3D**2-(h_BS-h_UT)**2)
                    if d_2D>d_BP:
                       d_3D=10**((PL-32.4-20*math.log10(f)+9.5*math.log10(d_BP**2+(h_BS-h_UT)**2))/40)
                    d_UMi_LOS=d_3D
                    return(d_UMi_LOS)
                 case 2:
                     d_3D=10**((PL-22.4-21.3*math.log10(f)+0.3*(h_UT-1.5))/35.3)
                     d_UMi_NLOS=d_3D
                     return(d_UMi_NLOS)

            


h_BS=35 #float(input('please enter base station hight \n'))
h_UT=1.5 #float(input('please enter user terminal station hight \n'))
Cell_Range=TR_3GPP_38901(Senario,LOS_NLOS,PL,f,h_BS,h_UT)
print('Cell Range= '+str(Cell_Range)+' m')



if antenna_type==1:
    Site_Area=1.949*(Cell_Range/1000)**2
elif antenna_type==2:
    Site_Area=2.598*(Cell_Range/1000)**2
print("Site Area = "+str(Site_Area)+" km2")

No_Site_Coverage=area_size/Site_Area
print("Number of Sites = "+str(No_Site_Coverage))


    