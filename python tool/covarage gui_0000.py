import math
import tkinter as tk
from tkinter import ttk

from tkinter import font as tkfont

# Custom color scheme
BG_COLOR = "#f0f0f0"
FRAME_COLOR = "#ffffff"
ACCENT_COLOR = "#0078d7"
TEXT_COLOR = "#333333"
HIGHLIGHT_COLOR = "#e1f0fa"

def calculate():
    try:
        Bandwidth = 80 * 10**6
        
        # Get inputs
        antenna_configuration = antenna_var.get()
        CQI = cqi_var.get()
        f = float(freq_var.get())
        area = area_var.get()
        foliage_loss_type = foliage_var.get()
        LOS_NLOS = los_var.get()
        scenario = scenario_var.get()
        area_size = float(area_size_entry.get())
        antenna_type = antenna_type_var.get()
        
        # EIRP calculation
        match antenna_configuration:
            case 1:
                gnb_max_power = 79
                antenna_gain = 10
                beamforming_gain = 14
                cable_loss = 0
                config_text = "C-band/2.6 GHz 64T64R AAU"
            case 2:
                gnb_max_power = 53
                antenna_gain = 12
                beamforming_gain = 12
                cable_loss = 0
                config_text = "C-band/2.6 GHz 32T32R AAU"
            case 3:
                gnb_max_power = 53  
                antenna_gain = 15
                beamforming_gain = 9
                cable_loss = 0
                config_text = "C-band/2.6 GHz 16T16R AAU"
            case 4:
                gnb_max_power = 53.8
                antenna_gain = 16
                beamforming_gain = 5
                cable_loss = 5
                config_text = "C-band/2.6 GHz 8T8R RRU"
            case 5:
                gnb_max_power = 34
                antenna_gain = 23
                beamforming_gain = 3
                cable_loss = 0
                config_text = "mm Wave4TR4"
        
        EIRP = gnb_max_power + antenna_gain - cable_loss
        
        # UE parameters
        UE_antenna_gain = 0
        UE_Thermal_noise_power = -173.8 + 10 * math.log10(Bandwidth)
        UE_noise_figure = 7
        
        # SINR based on CQI
        match CQI:
            case 1:
                sinr = -6.7
                modulation_order = 'QPSK'
                code_rate = 0.076
            case 2:
                sinr = -4.7
                modulation_order = 'QPSK'
                code_rate = 0.12
            case 3:
                sinr = -2.3
                modulation_order = 'QPSK'
                code_rate = 0.19
            case 4:
                sinr = 0.2
                modulation_order = 'QPSK'
                code_rate = 0.3
            case 5:
                sinr = 2.4
                modulation_order = 'QPSK'
                code_rate = 0.44
            case 6:
                sinr = 4.3
                modulation_order = 'QPSK'
                code_rate = 0.59
            case 7:
                sinr = 5.9
                modulation_order = '16QAM'
                code_rate = 0.37
            case 8:
                sinr = 8.1
                modulation_order = '16QAM'
                code_rate = 0.48
            case 9:
                sinr = 10.3
                modulation_order = '16QAM'
                code_rate = 0.6
            case 10:
                sinr = 11.7
                modulation_order = '64QAM'
                code_rate = 0.45
            case 11:
                sinr = 14.1
                modulation_order = '64QAM'
                code_rate = 0.55
            case 12:
                sinr = 16.3
                modulation_order = '64QAM'
                code_rate = 0.65
            case 13:
                sinr = 18.7
                modulation_order = '64QAM'
                code_rate = 0.75
            case 14:
                sinr = 21
                modulation_order = '64QAM'
                code_rate = 0.85
            case 15:
                sinr = 22.7
                modulation_order = '64QAM'
                code_rate = 0.93
        UE_demodulation_threshold_SINR = sinr
        
        Receiver_Sensitivity = UE_Thermal_noise_power + UE_noise_figure + UE_demodulation_threshold_SINR
        
        # Losses
        match f:
            case 0.8:
                if area == 1:
                    penetration_loss = 18
                elif area == 2:
                    penetration_loss = 14
                elif area == 3:
                    penetration_loss = 10
                elif area == 4:
                    penetration_loss = 7
            case 1.8:
                if area == 1:
                    penetration_loss = 21
                elif area == 2:
                    penetration_loss = 17
                elif area == 3:
                    penetration_loss = 13
                elif area == 4:
                    penetration_loss = 10
            case 2.1:
                if area == 1:
                    penetration_loss = 22
                elif area == 2:
                    penetration_loss = 18
                elif area == 3:
                    penetration_loss = 14
                elif area == 4:
                    penetration_loss = 11
            case 2.6:
                if area == 1:
                    penetration_loss = 23
                elif area == 2:
                    penetration_loss = 19
                elif area == 3:
                    penetration_loss = 15
                elif area == 4:
                    penetration_loss = 12
            case 3.5:
                if area == 1:
                    penetration_loss = 26
                elif area == 2:
                    penetration_loss = 22
                elif area == 3:
                    penetration_loss = 18
                elif area == 4:
                    penetration_loss = 15
            case 4.5:
                if area == 1:
                    penetration_loss = 28
                elif area == 2:
                    penetration_loss = 24
                elif area == 3:
                    penetration_loss = 20
                elif area == 4:
                    penetration_loss = 17
            case 28:
                if area == 1:
                    penetration_loss = 38
                elif area == 2:
                    penetration_loss = 34
                elif area == 3:
                    penetration_loss = 30
                elif area == 4:
                    penetration_loss = 27
        
        # Foliage loss
        match foliage_loss_type:
            case 1:
                foliage_loss = 7.5 if f == 3.5 else 8
            case 2:
                foliage_loss = 8.5 if f == 3.5 else 15
            case 3:
                foliage_loss = 11 if f == 3.5 else 19
            case 4:
                foliage_loss = 19.5 if f == 3.5 else 24
            case 5:
                foliage_loss = 11 if f == 3.5 else 17
        
        # Body loss
        body_block_loss = 3 if f == 3.5 else 15
        
        Losses = penetration_loss + foliage_loss + body_block_loss
        
        # Margins
        interference_margin = 6 if f == 3.5 else 1
        rain_margin = 0 if f == 3.5 else 3
        
        match LOS_NLOS:
            case 1:
                slow_fading_margin = 4.16
            case 2:
                slow_fading_margin = 5.6
        
        Margins = interference_margin + rain_margin + slow_fading_margin
        
        # Path loss
        PL = EIRP - Losses - Margins + UE_antenna_gain - Receiver_Sensitivity
        
        # Cell range calculation
        def TR_3GPP_38901(scenario, LOS_NLOS, PL, f, h_BS, h_UT):
            match scenario:
                case 1:  # UMa
                    match LOS_NLOS:
                        case 1:  # LOS
                            d_BP = 4 * (h_BS - 1) * (h_UT - 1) * (f * 1e9 / 3e8)  # Replaced math.physconst with 3e8
                            d_3D = 10 ** ((PL - 28 - 20 * math.log10(f)) / 22)
                            d_2D = math.sqrt(d_3D ** 2 - (h_BS - h_UT) ** 2)
                            if d_2D > d_BP:
                                d_3D = 10 ** ((PL - 28 - 20 * math.log10(f) + 9 * math.log10(d_BP ** 2 + (h_BS - h_UT) ** 2)) / 40)
                            return d_3D
                        case 2:  # NLOS
                            d_3D = 10 ** ((PL - 13.54 - 20 * math.log10(f) + 0.6 * (h_UT - 1.5)) / 39.08)
                            return d_3D
                case 2:  # UMi
                    match LOS_NLOS:
                        case 1:  # LOS
                            d_BP = 4 * (h_BS - 1) * (h_UT - 1) * (f * 1e9 / 3e8)  # Replaced math.physconst with 3e8
                            d_3D = 10 ** ((PL - 32.4 - 20 * math.log10(f)) / 21)
                            d_2D = math.sqrt(d_3D ** 2 - (h_BS - h_UT) ** 2)
                            if d_2D > d_BP:
                                d_3D = 10 ** ((PL - 32.4 - 20 * math.log10(f) + 9.5 * math.log10(d_BP ** 2 + (h_BS - h_UT) ** 2)) / 40)
                            return d_3D
                        case 2:  # NLOS
                            d_3D = 10 ** ((PL - 22.4 - 21.3 * math.log10(f) + 0.3 * (h_UT - 1.5)) / 35.3)
                            return d_3D
        
        h_BS = 35
        h_UT = 1.5
        Cell_Range = TR_3GPP_38901(scenario, LOS_NLOS, PL, f, h_BS, h_UT)
        
        if antenna_type == 1:
            Site_Area = 1.949 * (Cell_Range / 1000) ** 2
        elif antenna_type == 2:
            Site_Area = 2.598 * (Cell_Range / 1000) ** 2
        
        No_Site_Coverage = area_size / Site_Area
        
        # Display results in the notebook
        results_text.config(state=tk.NORMAL)
        results_text.delete(1.0, tk.END)
        
        # Insert input parameters
        results_text.insert(tk.END, "=== INPUT PARAMETERS ===\n")
        results_text.insert(tk.END, f"Antenna Configuration: {config_text}\n")
        results_text.insert(tk.END, f"CQI: {CQI} ({modulation_order}, Code Rate: {code_rate})\n")
        results_text.insert(tk.END, f"Frequency: {f} GHz\n")
        results_text.insert(tk.END, f"Area Environment: {['Dense Urban', 'Urban', 'Sub Urban', 'Rural'][area-1]}\n")
        results_text.insert(tk.END, f"Foliage Loss Type: {['Space Tree', 'Dense Tree', '2 Tree', '3 Tree', 'Typical Foliage Loss'][foliage_loss_type-1]}\n")
        results_text.insert(tk.END, f"LOS/NLOS: {'LOS' if LOS_NLOS == 1 else 'NLOS'}\n")
        results_text.insert(tk.END, f"Scenario: {'UMa' if scenario == 1 else 'UMi'}\n")
        results_text.insert(tk.END, f"Area Size: {area_size} km²\n")
        results_text.insert(tk.END, f"Antenna Type: {'Directive' if antenna_type == 1 else 'Omni'}\n\n")
        
        # Insert calculation results
        results_text.insert(tk.END, "=== CALCULATION RESULTS ===\n")
        results_text.insert(tk.END, f"• EIRP: {EIRP:.2f} dB\n")
        results_text.insert(tk.END, f"• UE Antenna Gain: {UE_antenna_gain} dB\n")
        results_text.insert(tk.END, f"• UE Thermal Noise Power: {UE_Thermal_noise_power:.2f} dBm\n")
        results_text.insert(tk.END, f"• UE Noise Figure: {UE_noise_figure} dB\n")
        results_text.insert(tk.END, f"• UE Demodulation Threshold SINR: {UE_demodulation_threshold_SINR:.2f} dB\n")
        results_text.insert(tk.END, f"• Receiver Sensitivity: {Receiver_Sensitivity:.2f} dBm\n\n")
        
        # Insert losses
        results_text.insert(tk.END, "=== LOSSES ===\n")
        results_text.insert(tk.END, f"• Penetration Loss: {penetration_loss} dB\n")
        results_text.insert(tk.END, f"• Foliage Loss: {foliage_loss} dB\n")
        results_text.insert(tk.END, f"• Body Loss: {body_block_loss} dB\n")
        results_text.insert(tk.END, f"• TOTAL LOSSES: {Losses} dB\n\n")
        
        # Insert margins
        results_text.insert(tk.END, "=== MARGINS ===\n")
        results_text.insert(tk.END, f"• Interference Margin: {interference_margin} dB\n")
        results_text.insert(tk.END, f"• Rain Margin: {rain_margin} dB\n")
        results_text.insert(tk.END, f"• Slow Fading Margin: {slow_fading_margin} dB\n")
        results_text.insert(tk.END, f"• TOTAL MARGINS: {Margins} dB\n\n")
        
        # Insert coverage results with highlighting
        results_text.insert(tk.END, "=== COVERAGE RESULTS ===\n")
        results_text.insert(tk.END, f"• Maximum Allowable Path Loss: {PL:.2f} dB\n", 'highlight')
        results_text.insert(tk.END, f"• Cell Range: {Cell_Range:.2f} meters\n", 'highlight')
        results_text.insert(tk.END, f"• Site Area: {Site_Area:.2f} km²\n", 'highlight')
        results_text.insert(tk.END, f"• Number of Sites Required: {No_Site_Coverage:.2f}", 'highlight')
        
        results_text.config(state=tk.DISABLED)
    
    except Exception as e:
        results_text.config(state=tk.NORMAL)
        results_text.delete(1.0, tk.END)
        results_text.insert(tk.END, f"Error in calculation: {str(e)}")
        results_text.config(state=tk.DISABLED)

# Create main window
root = tk.Tk()
root.title("5G Network Coverage Calculator :  Graduation project_ALAZHAR_2025 / Mahmoud_yadem / Abdelrazik_abdelfattah / karim_khaled / Mohamed_Nashaat")
root.geometry("900x700")
root.configure(bg=BG_COLOR)

# Set custom style
style = ttk.Style()
style.theme_use('clam')

# Configure styles
style.configure('TFrame', background=FRAME_COLOR)
style.configure('TLabel', background=FRAME_COLOR, foreground=TEXT_COLOR, font=('Segoe UI', 9))
style.configure('TButton', background=ACCENT_COLOR, foreground='white', font=('Segoe UI', 9, 'bold'))
style.configure('TNotebook', background=BG_COLOR, borderwidth=0)
style.configure('TNotebook.Tab', background=BG_COLOR, foreground=TEXT_COLOR, padding=[10, 4], font=('Segoe UI', 9, 'bold'))
style.map('TNotebook.Tab', background=[('selected', FRAME_COLOR), ('active', HIGHLIGHT_COLOR)])
style.configure('TRadiobutton', background=FRAME_COLOR, foreground=TEXT_COLOR)
style.configure('TEntry', fieldbackground='white')
style.configure('TCombobox', fieldbackground='white')

# Header
header_frame = ttk.Frame(root, style='Header.TFrame')
header_frame.pack(fill='x', padx=10, pady=(10, 0))
header_label = ttk.Label(header_frame, 
                        text="5G NETWORK COVERAGE CALCULATOR", 
                        font=('Segoe UI', 14, 'bold'),
                        foreground=ACCENT_COLOR)
header_label.pack(pady=(5, 10))

# Create notebook (tabbed interface)
notebook = ttk.Notebook(root)
notebook.pack(padx=10, pady=(0, 10), fill='both', expand=True)

# Create frames for each tab
system_frame = ttk.Frame(notebook)
radio_frame = ttk.Frame(notebook)
traffic_frame = ttk.Frame(notebook)
results_frame = ttk.Frame(notebook)

notebook.add(system_frame, text='System Configuration')
notebook.add(radio_frame, text='Radio Parameters')
notebook.add(traffic_frame, text='Traffic Parameters')
notebook.add(results_frame, text='Results')

# Configure all frames to have consistent padding
for frame in [system_frame, radio_frame, traffic_frame, results_frame]:
    frame.grid_columnconfigure(0, weight=1)
    frame.grid_rowconfigure(0, weight=1)
    frame.configure(padding=15)

# System Configuration Tab
system_content = ttk.Frame(system_frame)
system_content.pack(fill='both', expand=True)

# Duplex Mode
duplex_frame = ttk.LabelFrame(system_content, text="Duplex Mode", padding=10)
duplex_frame.pack(fill='x', pady=5)
duplex_var = tk.StringVar(value="TDD")
ttk.Radiobutton(duplex_frame, text="TDD", variable=duplex_var, value="TDD").pack(side='left', padx=10)
ttk.Radiobutton(duplex_frame, text="FDD", variable=duplex_var, value="FDD").pack(side='left', padx=10)

# Direction
direction_frame = ttk.LabelFrame(system_content, text="Direction", padding=10)
direction_frame.pack(fill='x', pady=5)
direction_var = tk.StringVar(value="DL")
ttk.Radiobutton(direction_frame, text="DL", variable=direction_var, value="DL").pack(side='left', padx=10)
ttk.Radiobutton(direction_frame, text="UL", variable=direction_var, value="UL").pack(side='left', padx=10)

# DL Ratio (TDD only)
dl_ratio_frame = ttk.LabelFrame(system_content, text="DL Ratio (TDD only)", padding=10)
dl_ratio_frame.pack(fill='x', pady=5)
dl_ratio_var = tk.DoubleVar(value=0.8)
ttk.Entry(dl_ratio_frame, textvariable=dl_ratio_var, width=10).pack(side='left', padx=10)

# Frequency Range
freq_range_frame = ttk.LabelFrame(system_content, text="Frequency Range", padding=10)
freq_range_frame.pack(fill='x', pady=5)
freq_range_var = tk.StringVar(value="FR1")
ttk.Radiobutton(freq_range_frame, text="FR1 (Sub-6GHz)", variable=freq_range_var, value="FR1").pack(side='left', padx=10)
ttk.Radiobutton(freq_range_frame, text="FR2 (mmWave)", variable=freq_range_var, value="FR2").pack(side='left', padx=10)

# Radio Parameters Tab
radio_content = ttk.Frame(radio_frame)
radio_content.pack(fill='both', expand=True)

# Antenna Configuration
antenna_frame = ttk.LabelFrame(radio_content, text="Antenna Configuration", padding=10)
antenna_frame.pack(fill='x', pady=5)
antenna_var = tk.IntVar(value=1)
antenna_options = ["64T64R AAU", "32T32R AAU", "16T16R AAU", "8T8R RRU", "4TR4"]
for i, option in enumerate(antenna_options, start=1):
    ttk.Radiobutton(antenna_frame, text=option, variable=antenna_var, value=i).pack(side='left', padx=10)

# Frequency and CQI
freq_cqi_frame = ttk.Frame(radio_content)
freq_cqi_frame.pack(fill='x', pady=5)

# Frequency
freq_frame = ttk.LabelFrame(freq_cqi_frame, text="Frequency (GHz)", padding=10)
freq_frame.pack(side='left', fill='x', expand=True, padx=5)
freq_var = tk.StringVar(value="2.6")
freq_combobox = ttk.Combobox(freq_frame, textvariable=freq_var, values=["0.8", "1.8", "2.1", "2.6", "3.5", "4.5", "28"], width=8)
freq_combobox.pack(padx=10)

# CQI
cqi_frame = ttk.LabelFrame(freq_cqi_frame, text="CQI (1-15)", padding=10)
cqi_frame.pack(side='left', fill='x', expand=True, padx=5)
cqi_var = tk.IntVar(value=10)
ttk.Spinbox(cqi_frame, from_=1, to=15, textvariable=cqi_var, width=5).pack(padx=10)

# Scenario and LOS/NLOS
scenario_los_frame = ttk.Frame(radio_content)
scenario_los_frame.pack(fill='x', pady=5)

# Scenario
scenario_frame = ttk.LabelFrame(scenario_los_frame, text="Scenario", padding=10)
scenario_frame.pack(side='left', fill='x', expand=True, padx=5)
scenario_var = tk.IntVar(value=1)
ttk.Radiobutton(scenario_frame, text="UMa", variable=scenario_var, value=1).pack(side='left', padx=10)
ttk.Radiobutton(scenario_frame, text="UMi", variable=scenario_var, value=2).pack(side='left', padx=10)

# LOS/NLOS
los_frame = ttk.LabelFrame(scenario_los_frame, text="LOS/NLOS", padding=10)
los_frame.pack(side='left', fill='x', expand=True, padx=5)
los_var = tk.IntVar(value=1)
ttk.Radiobutton(los_frame, text="LOS", variable=los_var, value=1).pack(side='left', padx=10)
ttk.Radiobutton(los_frame, text="NLOS", variable=los_var, value=2).pack(side='left', padx=10)

# Traffic Parameters Tab
traffic_content = ttk.Frame(traffic_frame)
traffic_content.pack(fill='both', expand=True)

# Area Environment
area_frame = ttk.LabelFrame(traffic_content, text="Area Environment", padding=10)
area_frame.pack(fill='x', pady=5)
area_var = tk.IntVar(value=1)
area_options = ["Dense Urban", "Urban", "Sub Urban", "Rural"]
for i, option in enumerate(area_options, start=1):
    ttk.Radiobutton(area_frame, text=option, variable=area_var, value=i).pack(side='left', padx=10)

# Foliage Loss Type
foliage_frame = ttk.LabelFrame(traffic_content, text="Foliage Loss Type", padding=10)
foliage_frame.pack(fill='x', pady=5)
foliage_var = tk.IntVar(value=5)
foliage_options = ["Space Tree", "Dense Tree", "2 Tree", "3 Tree", "Typical Foliage Loss"]
for i, option in enumerate(foliage_options, start=1):
    ttk.Radiobutton(foliage_frame, text=option, variable=foliage_var, value=i).pack(side='left', padx=10)

# Antenna Type and Area Size
antenna_area_frame = ttk.Frame(traffic_content)
antenna_area_frame.pack(fill='x', pady=5)

# Antenna Type
antenna_type_frame = ttk.LabelFrame(antenna_area_frame, text="Antenna Type", padding=10)
antenna_type_frame.pack(side='left', fill='x', expand=True, padx=5)
antenna_type_var = tk.IntVar(value=1)
ttk.Radiobutton(antenna_type_frame, text="Directive", variable=antenna_type_var, value=1).pack(side='left', padx=10)
ttk.Radiobutton(antenna_type_frame, text="Omni", variable=antenna_type_var, value=2).pack(side='left', padx=10)

# Area Size
area_size_frame = ttk.LabelFrame(antenna_area_frame, text="Area Size (km²)", padding=10)
area_size_frame.pack(side='left', fill='x', expand=True, padx=5)
area_size_entry = ttk.Entry(area_size_frame)
area_size_entry.pack(padx=10)
area_size_entry.insert(0, "10")

# Results Tab
results_content = ttk.Frame(results_frame)
results_content.pack(fill='both', expand=True, padx=10, pady=10)

# Calculate button
button_frame = ttk.Frame(root)
button_frame.pack(pady=(0, 10))
calculate_button = ttk.Button(button_frame, text="CALCULATE COVERAGE", command=calculate)
calculate_button.pack(pady=5, ipadx=20, ipady=5)

# Results text area with scrollbar
results_text = tk.Text(results_content, wrap=tk.WORD, width=90, height=25, 
                      font=('Consolas', 10), bg='white', fg=TEXT_COLOR,
                      padx=10, pady=10, relief='flat', highlightthickness=0)
results_scroll = ttk.Scrollbar(results_content, orient="vertical", command=results_text.yview)
results_text.configure(yscrollcommand=results_scroll.set)
results_text.grid(row=0, column=0, sticky="nsew")
results_scroll.grid(row=0, column=1, sticky="ns")
results_content.grid_columnconfigure(0, weight=1)
results_content.grid_rowconfigure(0, weight=1)
results_text.config(state=tk.DISABLED)

# Configure tag for highlighting important results
results_text.tag_config('highlight', foreground=ACCENT_COLOR, font=('Consolas', 10, 'bold'))

root.mainloop()