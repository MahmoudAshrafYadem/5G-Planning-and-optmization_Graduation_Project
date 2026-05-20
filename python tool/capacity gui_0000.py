import tkinter as tk
from tkinter import ttk, messagebox
import math

class ProfessionalNetworkCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("5G Network Capacity Calculator :  Graduation project_ALAZHAR_2025 / Mahmoud_yadem / Abdelrazik_abdelfattah / karim_khaled / Mohamed_Nashaat")
        self.root.geometry("1000x750")
        
        # Custom color scheme
        self.BG_COLOR = "#f0f0f0"
        self.FRAME_COLOR = "#ffffff"
        self.ACCENT_COLOR = "#0078d7"
        self.TEXT_COLOR = "#333333"
        self.HIGHLIGHT_COLOR = "#e1f0fa"
        
        # Set custom style
        self.set_styles()
        
        # Create header
        self.create_header()
        
        # Create notebook for tabs
        self.create_notebook()
        
        # Initialize variables
        self.init_variables()
        
        # Create widgets for each tab
        self.create_system_tab()
        self.create_parameters_tab()
        self.create_traffic_tab()
        self.create_results_tab()
        
        # Add calculate button
        self.create_calculate_button()
        
    def set_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('TFrame', background=self.FRAME_COLOR)
        style.configure('TLabel', background=self.FRAME_COLOR, foreground=self.TEXT_COLOR, font=('Segoe UI', 9))
        style.configure('TButton', background=self.ACCENT_COLOR, foreground='white', font=('Segoe UI', 9, 'bold'))
        style.configure('TNotebook', background=self.BG_COLOR, borderwidth=0)
        style.configure('TNotebook.Tab', background=self.BG_COLOR, foreground=self.TEXT_COLOR, 
                       padding=[10, 4], font=('Segoe UI', 9, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', self.FRAME_COLOR), ('active', self.HIGHLIGHT_COLOR)])
        style.configure('TRadiobutton', background=self.FRAME_COLOR, foreground=self.TEXT_COLOR)
        style.configure('TEntry', fieldbackground='white')
        style.configure('TCombobox', fieldbackground='white')
        style.configure('Header.TFrame', background=self.BG_COLOR)
        style.configure('Header.TLabel', background=self.BG_COLOR, foreground=self.ACCENT_COLOR, 
                       font=('Segoe UI', 14, 'bold'))
        
    def create_header(self):
        header_frame = ttk.Frame(self.root, style='Header.TFrame')
        header_frame.pack(fill='x', padx=10, pady=(10, 0))
        header_label = ttk.Label(header_frame, 
                                text="5G NETWORK CAPACITY CALCULATOR", 
                                style='Header.TLabel')
        header_label.pack(pady=(5, 10))
        
    def create_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(padx=10, pady=(0, 10), fill='both', expand=True)
        
        # Create tabs
        self.system_tab = ttk.Frame(self.notebook)
        self.parameters_tab = ttk.Frame(self.notebook)
        self.traffic_tab = ttk.Frame(self.notebook)
        self.results_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.system_tab, text='System Configuration')
        self.notebook.add(self.parameters_tab, text='Radio Parameters')
        self.notebook.add(self.traffic_tab, text='Traffic Parameters')
        self.notebook.add(self.results_tab, text='Results')
        
        # Configure all frames to have consistent padding
        for frame in [self.system_tab, self.parameters_tab, self.traffic_tab, self.results_tab]:
            frame.grid_columnconfigure(0, weight=1)
            frame.grid_rowconfigure(0, weight=1)
            frame.configure(padding=15)
    
    def create_calculate_button(self):
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=(0, 10))
        self.calculate_button = ttk.Button(button_frame, 
                                         text="CALCULATE CAPACITY", 
                                         command=self.show_results,
                                         style='TButton')
        self.calculate_button.pack(pady=5, ipadx=20, ipady=5)
    
    def init_variables(self):
        # System Configuration
        self.TDD_FDD = tk.IntVar(value=1)
        self.DL_UL = tk.IntVar(value=1)
        self.DL_ratio = tk.DoubleVar(value=0.8)
        self.FR = tk.IntVar(value=1)
        
        # Radio Parameters
        self.SCS_index = tk.IntVar(value=1)
        self.BW_index = tk.IntVar(value=1)
        self.modu_tec = tk.IntVar(value=1)
        self.cycle_prefix = tk.IntVar(value=1)
        self.No_of_carriers = tk.IntVar(value=1)
        self.No_of_layers = tk.IntVar(value=8)
        
        # Traffic Parameters
        self.total_population = tk.IntVar(value=109091)
        self.Mobile_penetration = tk.DoubleVar(value=1.25)
        self.Operator_market_share = tk.DoubleVar(value=0.3)
        self.BHAU = tk.DoubleVar(value=0.8)
        
        # Voice
        self.voicecall_session_bearer = tk.DoubleVar(value=0.064)
        self.voicecall_Session_time = tk.IntVar(value=5)
        self.voicecall_session_duty_ratio = tk.DoubleVar(value=0.45)
        self.voice_penetration = tk.DoubleVar(value=0.25)
        self.voice_BHSA = tk.IntVar(value=3)
        
        # Browsing
        self.browsing_session_bearer = tk.DoubleVar(value=1.5)
        self.browsing_Session_time = tk.IntVar(value=25)
        self.browsing_session_duty_ratio = tk.DoubleVar(value=0.1)
        self.browsing_penetration = tk.DoubleVar(value=0.25)
        self.browsing_BHSA = tk.IntVar(value=5)
        
        # Streaming
        self.streaming_session_bearer = tk.DoubleVar(value=9)
        self.streaming_Session_time = tk.IntVar(value=30)
        self.streaming_session_duty_ratio = tk.DoubleVar(value=0.4)
        self.streaming_penetration = tk.DoubleVar(value=0.25)
        self.streaming_BHSA = tk.IntVar(value=1)
        
        # Gaming
        self.gaming_session_bearer = tk.DoubleVar(value=4)
        self.gaming_Session_time = tk.IntVar(value=30)
        self.gaming_session_duty_ratio = tk.DoubleVar(value=0.25)
        self.gaming_penetration = tk.DoubleVar(value=0.25)
        self.gaming_BHSA = tk.IntVar(value=2)
        
    def create_system_tab(self):
        # System Configuration Frame
        frame = ttk.Frame(self.system_tab)
        frame.pack(fill='both', expand=True)
        
        # Duplex Mode
        duplex_frame = ttk.LabelFrame(frame, text="Duplex Mode", padding=10)
        duplex_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(duplex_frame, text="TDD", variable=self.TDD_FDD, value=1).pack(side='left', padx=10)
        ttk.Radiobutton(duplex_frame, text="FDD", variable=self.TDD_FDD, value=2).pack(side='left', padx=10)
        
        # Direction
        direction_frame = ttk.LabelFrame(frame, text="Direction", padding=10)
        direction_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(direction_frame, text="DL", variable=self.DL_UL, value=1).pack(side='left', padx=10)
        ttk.Radiobutton(direction_frame, text="UL", variable=self.DL_UL, value=2).pack(side='left', padx=10)
        
        # DL Ratio (only for TDD)
        dl_ratio_frame = ttk.LabelFrame(frame, text="DL Ratio (TDD only)", padding=10)
        dl_ratio_frame.pack(fill='x', pady=5)
        ttk.Entry(dl_ratio_frame, textvariable=self.DL_ratio, width=10).pack(side='left', padx=10)
        
        # Frequency Range
        freq_range_frame = ttk.LabelFrame(frame, text="Frequency Range", padding=10)
        freq_range_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(freq_range_frame, text="FR1 (Sub-6GHz)", variable=self.FR, value=1).pack(side='left', padx=10)
        ttk.Radiobutton(freq_range_frame, text="FR2 (mmWave)", variable=self.FR, value=2).pack(side='left', padx=10)
        
    def create_parameters_tab(self):
        # Radio Parameters Frame
        frame = ttk.Frame(self.parameters_tab)
        frame.pack(fill='both', expand=True)
        
        # Modulation Technique
        mod_frame = ttk.LabelFrame(frame, text="Modulation Order", padding=10)
        mod_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(mod_frame, text="QPSK", variable=self.modu_tec, value=1).pack(side='left', padx=10)
        ttk.Radiobutton(mod_frame, text="16QAM", variable=self.modu_tec, value=2).pack(side='left', padx=10)
        ttk.Radiobutton(mod_frame, text="64QAM", variable=self.modu_tec, value=3).pack(side='left', padx=10)
        ttk.Radiobutton(mod_frame, text="256QAM", variable=self.modu_tec, value=4).pack(side='left', padx=10)
        
        # Cyclic Prefix
        cp_frame = ttk.LabelFrame(frame, text="Cyclic Prefix", padding=10)
        cp_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(cp_frame, text="Normal", variable=self.cycle_prefix, value=1).pack(side='left', padx=10)
        ttk.Radiobutton(cp_frame, text="Extended", variable=self.cycle_prefix, value=2).pack(side='left', padx=10)
        
        # Number of Carriers and Layers
        carriers_layers_frame = ttk.Frame(frame)
        carriers_layers_frame.pack(fill='x', pady=5)
        
        # Number of Carriers
        carriers_frame = ttk.LabelFrame(carriers_layers_frame, text="Number of Carriers", padding=10)
        carriers_frame.pack(side='left', fill='x', expand=True, padx=5)
        ttk.Entry(carriers_frame, textvariable=self.No_of_carriers, width=10).pack(padx=10)
        
        # Number of Layers
        layers_frame = ttk.LabelFrame(carriers_layers_frame, text="Number of Layers", padding=10)
        layers_frame.pack(side='left', fill='x', expand=True, padx=5)
        ttk.Entry(layers_frame, textvariable=self.No_of_layers, width=10).pack(padx=10)
        
        # SCS and BW will be handled dynamically based on FR selection
        self.SCS_frame = ttk.LabelFrame(frame, text="Subcarrier Spacing (SCS)", padding=10)
        self.SCS_frame.pack(fill='x', pady=5)
        
        self.BW_frame = ttk.LabelFrame(frame, text="Bandwidth", padding=10)
        self.BW_frame.pack(fill='x', pady=5)
        
        # Update SCS and BW options based on FR
        self.update_scs_bw_options()
        self.FR.trace_add('write', lambda *args: self.update_scs_bw_options())
        
    def update_scs_bw_options(self):
        # Clear previous options
        for widget in self.SCS_frame.winfo_children():
            widget.destroy()
        for widget in self.BW_frame.winfo_children():
            widget.destroy()
            
        if self.FR.get() == 1:  # FR1
            # SCS options for FR1
            ttk.Radiobutton(self.SCS_frame, text="15 kHz", variable=self.SCS_index, value=1).pack(side='left', padx=10)
            ttk.Radiobutton(self.SCS_frame, text="30 kHz", variable=self.SCS_index, value=2).pack(side='left', padx=10)
            ttk.Radiobutton(self.SCS_frame, text="60 kHz", variable=self.SCS_index, value=3).pack(side='left', padx=10)
            
            # BW options for FR1
            bw_options = ["5 MHz", "10 MHz", "15 MHz", "20 MHz", "30 MHz", "40 MHz", 
                          "50 MHz", "60 MHz", "80 MHz", "90 MHz", "100 MHz"]
            for i, bw in enumerate(bw_options, start=1):
                ttk.Radiobutton(self.BW_frame, text=bw, variable=self.BW_index, value=i).pack(side='left', padx=10)
        else:  # FR2
            # SCS options for FR2
            ttk.Radiobutton(self.SCS_frame, text="60 kHz", variable=self.SCS_index, value=3).pack(side='left', padx=10)
            ttk.Radiobutton(self.SCS_frame, text="120 kHz", variable=self.SCS_index, value=4).pack(side='left', padx=10)
            
            # BW options for FR2
            bw_options = ["50 MHz", "100 MHz", "200 MHz", "400 MHz"]
            for i, bw in enumerate(bw_options, start=1):
                ttk.Radiobutton(self.BW_frame, text=bw, variable=self.BW_index, value=i).pack(side='left', padx=10)
    
    def create_traffic_tab(self):
        # Traffic Parameters Frame
        frame = ttk.Frame(self.traffic_tab)
        frame.pack(fill='both', expand=True)
        
        # User Parameters Frame
        user_frame = ttk.LabelFrame(frame, text="User Parameters", padding=10)
        user_frame.pack(fill='x', pady=5)
        
        # Total Population
        ttk.Label(user_frame, text="Total Population:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(user_frame, textvariable=self.total_population, width=15).grid(row=0, column=1, sticky='w', padx=5, pady=2)
        
        # Mobile Penetration
        ttk.Label(user_frame, text="Mobile Penetration:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(user_frame, textvariable=self.Mobile_penetration, width=15).grid(row=1, column=1, sticky='w', padx=5, pady=2)
        
        # Operator Market Share
        ttk.Label(user_frame, text="Operator Market Share:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(user_frame, textvariable=self.Operator_market_share, width=15).grid(row=2, column=1, sticky='w', padx=5, pady=2)
        
        # BHAU
        ttk.Label(user_frame, text="Busy Hour Active Users (BHAU):").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(user_frame, textvariable=self.BHAU, width=15).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        # Traffic Types Frame
        traffic_types_frame = ttk.Frame(frame)
        traffic_types_frame.pack(fill='both', expand=True, pady=5)
        
        # Voice Traffic
        voice_frame = ttk.LabelFrame(traffic_types_frame, text="Voice Traffic", padding=10)
        voice_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        ttk.Label(voice_frame, text="Session Bearer (Mbps):").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(voice_frame, textvariable=self.voicecall_session_bearer, width=10).grid(row=0, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(voice_frame, text="Session Time (min):").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(voice_frame, textvariable=self.voicecall_Session_time, width=10).grid(row=1, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(voice_frame, text="Session Duty Ratio:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(voice_frame, textvariable=self.voicecall_session_duty_ratio, width=10).grid(row=2, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(voice_frame, text="Penetration:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(voice_frame, textvariable=self.voice_penetration, width=10).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(voice_frame, text="BHSA:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(voice_frame, textvariable=self.voice_BHSA, width=10).grid(row=4, column=1, sticky='w', padx=5, pady=2)
        
        # Browsing Traffic
        browsing_frame = ttk.LabelFrame(traffic_types_frame, text="Browsing Traffic", padding=10)
        browsing_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        ttk.Label(browsing_frame, text="Session Bearer (Mbps):").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(browsing_frame, textvariable=self.browsing_session_bearer, width=10).grid(row=0, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(browsing_frame, text="Session Time (min):").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(browsing_frame, textvariable=self.browsing_Session_time, width=10).grid(row=1, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(browsing_frame, text="Session Duty Ratio:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(browsing_frame, textvariable=self.browsing_session_duty_ratio, width=10).grid(row=2, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(browsing_frame, text="Penetration:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(browsing_frame, textvariable=self.browsing_penetration, width=10).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(browsing_frame, text="BHSA:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(browsing_frame, textvariable=self.browsing_BHSA, width=10).grid(row=4, column=1, sticky='w', padx=5, pady=2)
        
        # Streaming Traffic
        streaming_frame = ttk.LabelFrame(traffic_types_frame, text="Streaming Traffic", padding=10)
        streaming_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        ttk.Label(streaming_frame, text="Session Bearer (Mbps):").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(streaming_frame, textvariable=self.streaming_session_bearer, width=10).grid(row=0, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(streaming_frame, text="Session Time (min):").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(streaming_frame, textvariable=self.streaming_Session_time, width=10).grid(row=1, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(streaming_frame, text="Session Duty Ratio:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(streaming_frame, textvariable=self.streaming_session_duty_ratio, width=10).grid(row=2, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(streaming_frame, text="Penetration:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(streaming_frame, textvariable=self.streaming_penetration, width=10).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(streaming_frame, text="BHSA:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(streaming_frame, textvariable=self.streaming_BHSA, width=10).grid(row=4, column=1, sticky='w', padx=5, pady=2)
        
        # Gaming Traffic
        gaming_frame = ttk.LabelFrame(traffic_types_frame, text="Gaming Traffic", padding=10)
        gaming_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        ttk.Label(gaming_frame, text="Session Bearer (Mbps):").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(gaming_frame, textvariable=self.gaming_session_bearer, width=10).grid(row=0, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(gaming_frame, text="Session Time (min):").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(gaming_frame, textvariable=self.gaming_Session_time, width=10).grid(row=1, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(gaming_frame, text="Session Duty Ratio:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(gaming_frame, textvariable=self.gaming_session_duty_ratio, width=10).grid(row=2, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(gaming_frame, text="Penetration:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(gaming_frame, textvariable=self.gaming_penetration, width=10).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        ttk.Label(gaming_frame, text="BHSA:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        ttk.Entry(gaming_frame, textvariable=self.gaming_BHSA, width=10).grid(row=4, column=1, sticky='w', padx=5, pady=2)
    
    def create_results_tab(self):
        # Results Frame
        frame = ttk.Frame(self.results_tab)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Text widget for results
        self.results_text = tk.Text(frame, wrap=tk.WORD, width=90, height=25, 
                                  font=('Consolas', 10), bg='white', fg=self.TEXT_COLOR,
                                  padx=10, pady=10, relief='flat', highlightthickness=0)
        self.results_scroll = ttk.Scrollbar(frame, orient="vertical", command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=self.results_scroll.set)
        self.results_text.grid(row=0, column=0, sticky="nsew")
        self.results_scroll.grid(row=0, column=1, sticky="ns")
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(0, weight=1)
        self.results_text.config(state=tk.DISABLED)
        
        # Configure tag for highlighting the final result
        self.results_text.tag_config('highlight', foreground=self.ACCENT_COLOR, font=('Consolas', 10, 'bold'))
    
    def show_results(self):
        try:
            # Get all input values
            TDD_FDD = self.TDD_FDD.get()
            DL_UL = self.DL_UL.get()
            DL_ratio = self.DL_ratio.get()
            FR = self.FR.get()
            modu_tec = self.modu_tec.get()
            SCS_index = self.SCS_index.get()
            BW_index = self.BW_index.get()
            cycle_prefix = self.cycle_prefix.get()
            No_of_carriers = self.No_of_carriers.get()
            No_of_layers = self.No_of_layers.get()
            
            # Calculate scaling factor
            if TDD_FDD == 1:
                Scaling_factor = 0.8
            else:
                Scaling_factor = 1
            
            # Define NRB tables
            NRB_FR1 = [
                [25,  52,  79, 106, 133, 160, 216, 270, float('nan'), float('nan'), float('nan'), float('nan')],
                [11,  24,  38,  51,  65,  78, 106, 133, 162, 217, 245, 273],
                [float('nan'), 11, 18, 24, 31, 38, 51, 65, 79, 107, 121, 135]
            ]
            NRB_FR2 = [
                [66, 132, 264, float('nan')],
                [32, 66, 132, 264]
            ]
            
            # Calculate number of RBs
            if FR == 1:
                if DL_UL == 1:
                    OH = 0.14
                else:
                    OH = 0.08
                
                number_of_RBs = NRB_FR1[SCS_index-1][BW_index]
            else:
                if DL_UL == 1:
                    OH = 0.18
                else:
                    OH = 0.10
                
                number_of_RBs = NRB_FR2[SCS_index-3][BW_index-1]
            
            number_of_slots_per_second = 2**(SCS_index-1)*(1000)
            No_of_RBsinsec = number_of_RBs * number_of_slots_per_second
            
            # Calculate number of REs per RB
            if cycle_prefix == 1:
                No_of_REsperRB = 12 * 14
            elif cycle_prefix == 2:
                No_of_REsperRB = 12 * 12
            
            # Determine modulation order
            if modu_tec == 1:
                No_of_bits_per_symbol = 2
            elif modu_tec == 2:
                No_of_bits_per_symbol = 4
            elif modu_tec == 3:
                No_of_bits_per_symbol = 6
            elif modu_tec == 4:
                No_of_bits_per_symbol = 8
            
            # Determine code rate
            Code_Rate_QPSK = [0.115, 0.15, 0.185, 0.238, 0.302, 0.366, 0.430, 0.517, 0.581, 0.666]
            Code_Rate_16QAM = [0.333, 0.365, 0.413, 0.477, 0.540, 0.588, 0.636]
            Code_Rate_64QAM = [0.424, 0.456, 0.509, 0.551, 0.594, 0.637, 0.707, 0.76, 0.787, 0.849, 0.881]
            Code_Rate_256QAM = [0.661, 0.685, 0.733, 0.765, 0.817, 0.845, 0.883]
            
            if modu_tec == 1:
                R_max = max(Code_Rate_QPSK)
            elif modu_tec == 2:
                R_max = max(Code_Rate_16QAM)
            elif modu_tec == 3:
                R_max = max(Code_Rate_64QAM)
            elif modu_tec == 4:
                R_max = max(Code_Rate_256QAM)
            
            # Calculate cell traffic
            T_cell = (10**-6) * No_of_carriers * No_of_layers * No_of_bits_per_symbol * Scaling_factor * R_max * No_of_RBsinsec * No_of_REsperRB * (1 - OH)
            
            # Calculate site capacity
            Q = 0.8
            No_of_cells = 3
            
            if TDD_FDD == 1:
                site_capacity = T_cell * No_of_cells * DL_ratio * Q
            else:
                site_capacity = T_cell * No_of_cells * Q
            
            # Calculate active users
            total_population = self.total_population.get()
            Mobile_penetration = self.Mobile_penetration.get()
            Operator_market_share = self.Operator_market_share.get()
            BHAU = self.BHAU.get()
            
            No_of_Active_users = total_population * Mobile_penetration * Operator_market_share * BHAU
            
            # Calculate traffic types
            BLER = 0.01
            
            # Voice traffic
            voicecall_session_bearer = self.voicecall_session_bearer.get()
            voicecall_Session_time = self.voicecall_Session_time.get()
            voicecall_session_duty_ratio = self.voicecall_session_duty_ratio.get()
            voicecall_traffic = (voicecall_session_bearer) * (voicecall_Session_time) * 60 * (voicecall_session_duty_ratio) / (1 - BLER)
            
            voice_penetration = self.voice_penetration.get()
            voice_BHSA = self.voice_BHSA.get()
            voice_traffic_per_user = voicecall_traffic * voice_penetration * voice_BHSA
            
            # Browsing traffic
            browsing_session_bearer = self.browsing_session_bearer.get()
            browsing_Session_time = self.browsing_Session_time.get()
            browsing_session_duty_ratio = self.browsing_session_duty_ratio.get()
            browsing_traffic = (browsing_session_bearer) * (browsing_Session_time) * 60 * (browsing_session_duty_ratio) / (1 - BLER)
            
            browsing_penetration = self.browsing_penetration.get()
            browsing_BHSA = self.browsing_BHSA.get()
            browsing_traffic_per_user = browsing_traffic * browsing_penetration * browsing_BHSA
            
            # Streaming traffic
            streaming_session_bearer = self.streaming_session_bearer.get()
            streaming_Session_time = self.streaming_Session_time.get()
            streaming_session_duty_ratio = self.streaming_session_duty_ratio.get()
            streaming_traffic = (streaming_session_bearer) * (streaming_Session_time) * 60 * (streaming_session_duty_ratio) / (1 - BLER)
            
            streaming_penetration = self.streaming_penetration.get()
            streaming_BHSA = self.streaming_BHSA.get()
            streaming_traffic_per_user = streaming_traffic * streaming_penetration * streaming_BHSA
            
            # Gaming traffic
            gaming_session_bearer = self.gaming_session_bearer.get()
            gaming_Session_time = self.gaming_Session_time.get()
            gaming_session_duty_ratio = self.gaming_session_duty_ratio.get()
            gaming_traffic = (gaming_session_bearer) * (gaming_Session_time) * 60 * (gaming_session_duty_ratio) / (1 - BLER)
            
            gaming_penetration = self.gaming_penetration.get()
            gaming_BHSA = self.gaming_BHSA.get()
            gaming_traffic_per_user = gaming_traffic * gaming_penetration * gaming_BHSA
            
            # Total traffic per user
            traffic_per_user = voice_traffic_per_user + browsing_traffic_per_user + streaming_traffic_per_user + gaming_traffic_per_user
            
            # Area traffic
            total_area_traffic = No_of_Active_users * traffic_per_user / (3600)
            
            # Number of sites
            No_of_site = total_area_traffic / site_capacity
            
            # Display results with professional formatting
            results = f"""=== RADIO PARAMETERS ===
• Scaling Factor: {Scaling_factor}
• Number of RBs: {number_of_RBs}
• Number of RBs in Second: {No_of_RBsinsec:.2f}
• Control Channel Percentage (Over Head): {OH:.2f}
• Number of REs per RB: {No_of_REsperRB}
• Maximum modulation order: {No_of_bits_per_symbol}
• Code Rate (Rmax): {R_max:.3f}

=== CAPACITY RESULTS ===
• Cell Traffic: {T_cell:.2f} Mbps
• Site Capacity: {site_capacity:.2f} Mbps

=== USER STATISTICS ===
• Number of Active Users: {No_of_Active_users:.0f}

=== TRAFFIC ANALYSIS ===
• Voice Traffic: {voicecall_traffic:.2f} Mbps
• Voice Traffic per User: {voice_traffic_per_user:.2f} Mbps
• Browsing Traffic: {browsing_traffic:.2f} Mbps
• Browsing Traffic per User: {browsing_traffic_per_user:.2f} Mbps
• Streaming Traffic: {streaming_traffic:.2f} Mbps
• Streaming Traffic per User: {streaming_traffic_per_user:.2f} Mbps
• Gaming Traffic: {gaming_traffic:.2f} Mbps
• Gaming Traffic per User: {gaming_traffic_per_user:.2f} Mbps
• Total Traffic per User: {traffic_per_user:.2f} Mbps
• Area Traffic: {total_area_traffic:.2f} Mbps

=== FINAL RESULT ===
• Total Number of Sites Needed: {No_of_site:.2f}"""
            
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, results)
            
            # Highlight ONLY the final result line in blue
            final_result_pos = self.results_text.search("Total Number of Sites Needed:", "1.0", tk.END)
            if final_result_pos:
                line_end = self.results_text.index(f"{final_result_pos} lineend")
                self.results_text.tag_add("highlight", final_result_pos, line_end)
            
            self.results_text.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during calculation:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ProfessionalNetworkCalculator(root)
    root.mainloop()