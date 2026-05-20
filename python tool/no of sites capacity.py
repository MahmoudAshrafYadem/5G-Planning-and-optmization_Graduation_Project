import math

TDD_FDD=int(input('please enter 1-tdd  2-fdd\n'))
DL_UL=int(input('please enter 1-DL  2-UL\n'))
DL_ratio=0.8
FR=int(input('please enter 1-FR1  2-FR2\n'))
modu_tec=int(input('please choose modulation order: 1-Qpsk 2-16QAM 3-64QAM 4-256QAM\n'))
match FR:
    case 1:
        SCS_index=int(input('please choose SCS: 1-15kHz 2-30KHZ 3-60KHZ \n'))
        BW_index=int(input('please choose Bandwidth: 1-5MHz 2-10MHZ 3-15MHZ 4-20MHZ 5-30MHZ 6-40MHZ 7-50MHZ 8-60MHZ 9-80MHZ 10-90MHZ 11-100MHZ \n'))

    case 2:
        SCS_index=int(input('please choose SCS: 3-60KHZ 4-120KHZ \n'))
        BW_index=int(input('please choose SCS: 1-50MHz 2-100MHZ 3-200MHZ 4-400MHZ\n'))
cycle_prefix=int(input('please choose cyclic_refix: 1-normal 2-extended\n'))  
No_of_carriers=1
No_of_layers=8
if TDD_FDD==1:
    Scaling_factor=.8
else:
   Scaling_factor=1
print("Scaling Factor = "+str(Scaling_factor))
NRB_FR1 = [
    [25,  52,  79, 106, 133, 160, 216, 270, float('nan'), float('nan'), float('nan'), float('nan')],
    [11,  24,  38,  51,  65,  78, 106, 133, 162, 217, 245, 273],
    [float('nan'), 11, 18, 24, 31, 38, 51, 65, 79, 107, 121, 135]
]
NRB_FR2 = [
    [66, 132, 264, float('nan')],
    [32, 66, 132, 264]
]
if FR==1:
    if DL_UL==1:
        OH=0.14
    else:
        OH=0.08
    
    number_of_RBs=NRB_FR1[SCS_index-1][BW_index]
else:
    if DL_UL==1:
        OH=0.18
    else:
        OH=0.10
    
    number_of_RBs=NRB_FR2[SCS_index-3,BW_index]

number_of_slots_per_second=2**(SCS_index-1)*(1000)
No_of_RBsinsec=number_of_RBs*number_of_slots_per_second


print("Number of RBs = "+str(number_of_RBs))
print("Number of RBs in Second = "+str(No_of_RBsinsec))
print("Control Channel Percentage (Over Head) = "+str(OH))
if cycle_prefix==1:
    No_of_REsperRB = 12 * 14
elif cycle_prefix==2:
    No_of_REsperRB = 12 * 12

print("Number of REs per RB = "+str(No_of_REsperRB))


if modu_tec==1:
    No_of_bits_per_symbol=2
elif modu_tec==2:
    No_of_bits_per_symbol=4
elif modu_tec==3:
    No_of_bits_per_symbol=6
elif modu_tec==4:
    No_of_bits_per_symbol=8

print("Maximum modulation order = "+str(No_of_bits_per_symbol))

Code_Rate_QPSK=[0.115,0.15,0.185, 0.238, 0.302, 0.366, 0.430, 0.517, 0.581, 0.666]
Code_Rate_16QAM=[0.333, 0.365, 0.413, 0.477, 0.540 ,0.588, 0.636]
Code_Rate_64QAM=[0.424 ,0.456, 0.509, 0.551, 0.594, 0.637, 0.707, 0.76, 0.787, 0.849, 0.881]
Code_Rate_256QAM=[0.661, 0.685, 0.733, 0.765, 0.817, 0.845, 0.883]

if modu_tec==1:
    R_max=max(Code_Rate_QPSK)
elif modu_tec==2:
    R_max=max(Code_Rate_16QAM)
elif modu_tec==3:
    R_max=max(Code_Rate_64QAM)
elif modu_tec==4:
   R_max=max(Code_Rate_256QAM)


R_max =  R_max

print("Code Rate (Rmax) = "+str(R_max))


T_cell=(10**-6)*No_of_carriers*No_of_layers*No_of_bits_per_symbol*Scaling_factor*R_max*No_of_RBsinsec*No_of_REsperRB*( 1 - OH)

print("cell traffic= "+str(T_cell)+"Mbps")

#site capacity
Q=0.8
No_of_cells=3

if TDD_FDD==1:
    site_capacity=T_cell*No_of_cells*DL_ratio*Q
else:
    site_capacity=T_cell*No_of_cells*Q
print("Site Capacity "+str(site_capacity)+" Mbps")
total_population=109091
Mobile_penetration=1.25
Operator_market_share=0.3
BHAU=0.8
No_of_Active_users = total_population * Mobile_penetration * Operator_market_share * BHAU
print("Number of Active Users = "+str(No_of_Active_users))
#Traffic per user :
BLER=0.01
#for Voice call traffic
voicecall_session_bearer=0.064
voicecall_Session_time=5
voicecall_session_duty_ratio=0.45
voicecall_traffic = ( voicecall_session_bearer ) * ( voicecall_Session_time ) *60* ( voicecall_session_duty_ratio ) / ( 1-BLER )
print("Voice Traffic = "+str(voicecall_traffic)+" Mbps")
voice_penetration=0.25
voice_BHSA=3
voice_traffic_per_user=voicecall_traffic*voice_penetration*voice_BHSA
print("Voice Traffic per User = "+str(voice_traffic_per_user)+" Mbps")
#for Browsing traffic 
browsing_session_bearer=1.5
browsing_Session_time=25
browsing_session_duty_ratio=0.1
browsing_traffic = ( browsing_session_bearer ) * ( browsing_Session_time ) *60* ( browsing_session_duty_ratio ) / ( 1-BLER )
print("Browsing Traffic = "+str(browsing_traffic)+" Mbps")
browsing_penetration=0.25
browsing_BHSA=5
browsing_traffic_per_user=browsing_traffic*browsing_penetration*browsing_BHSA
print(("Browsing Traffic per User ="+str(browsing_traffic_per_user)+" Mbps"))
#for Streaming traffic
streaming_session_bearer=9
streaming_Session_time=30
streaming_session_duty_ratio=0.4
streaming_traffic = ( streaming_session_bearer ) * ( streaming_Session_time ) *60* ( streaming_session_duty_ratio ) / ( 1-BLER )
print("Streaming Traffic = "+str(streaming_traffic)+" Mbps")
streaming_penetration=0.25
streaming_BHSA=1
streaming_traffic_per_user=streaming_traffic*streaming_penetration*streaming_BHSA
print("Streaming Traffic per User ="+str(streaming_traffic_per_user)+" Mbps")
#for Gaming traffic
gaming_session_bearer=4
gaming_Session_time=30
gaming_session_duty_ratio=0.25
gaming_traffic = ( gaming_session_bearer ) * ( gaming_Session_time ) *60* ( gaming_session_duty_ratio ) / ( 1-BLER )
print("gaming Traffic = "+str(gaming_traffic)+" Mbps")
gaming_penetration=0.25
gaming_BHSA=2
gaming_traffic_per_user=gaming_traffic*gaming_penetration*gaming_BHSA
print("gaming Traffic per User = "+str(gaming_traffic_per_user)+" Mbps")
traffic_per_user = voice_traffic_per_user + browsing_traffic_per_user + streaming_traffic_per_user + gaming_traffic_per_user
print("Traffic per User = "+str(traffic_per_user)+" Mbps")
total_area_traffic=  No_of_Active_users * traffic_per_user/(3600)
print("Area Traffic ="+ str(total_area_traffic)+" Mbps")

#Number Of Sites Based on Capacity:
No_of_site = total_area_traffic / site_capacity
print("Total Number of Sites = "+str(No_of_site))