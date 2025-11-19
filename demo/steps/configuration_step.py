# -*- coding: utf-8 -*-
import sys
import os
import wx

# Add src to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src_dir = os.path.join(parent_dir, 'src')
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from wx_wizard import WizardStep


class ConfigurationStep(WizardStep):
    """Configuration step"""
    
    def __init__(self, wizard_app):
        super().__init__(wizard_app)
        self.config_choice = "standard"
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="Configuration")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        info = wx.StaticText(content_panel, label="Select configuration type:")
        self.content_panel_sizer.Add(info, 0, wx.ALL, 10)
        
        # Radio buttons
        radio_frame = wx.Panel(content_panel)
        radio_frame.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
        radio_sizer = wx.BoxSizer(wx.VERTICAL)
        radio_frame.SetSizer(radio_sizer)
        
        self.standard_radio = wx.RadioButton(radio_frame, label="Standard", 
                                            style=wx.RB_GROUP)
        self.standard_radio.SetValue(True)
        self.standard_radio.Bind(wx.EVT_RADIOBUTTON, lambda e: setattr(self, 'config_choice', 'standard'))
        radio_sizer.Add(self.standard_radio, 0, wx.ALL, 5)
        
        self.minimal_radio = wx.RadioButton(radio_frame, label="Minimal")
        self.minimal_radio.Bind(wx.EVT_RADIOBUTTON, lambda e: setattr(self, 'config_choice', 'minimal'))
        radio_sizer.Add(self.minimal_radio, 0, wx.ALL, 5)
        
        self.full_radio = wx.RadioButton(radio_frame, label="Full")
        self.full_radio.Bind(wx.EVT_RADIOBUTTON, lambda e: setattr(self, 'config_choice', 'full'))
        radio_sizer.Add(self.full_radio, 0, wx.ALL, 5)
        
        self.content_panel_sizer.Add(radio_frame, 0, wx.ALL, 10)
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        return None

