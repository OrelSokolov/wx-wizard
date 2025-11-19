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


class ThemeStep(WizardStep):
    """Step for selecting theme"""
    
    def __init__(self, wizard_app):
        super().__init__(wizard_app)
        # Note: wxPython doesn't have themes like tkinter, so we'll show available color schemes
        self.theme_choice = None
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="Theme Selection")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        info = wx.StaticText(content_panel, 
                           label="wxPython uses system colors automatically.\n"
                                 "The wizard adapts to your system theme.")
        self.content_panel_sizer.Add(info, 0, wx.ALL, 10)
        
        # Show current system colors info
        current_bg = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW)
        current_fg = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOWTEXT)
        
        color_info = wx.StaticText(content_panel, 
                                 label=f"Background: RGB{current_bg.Get()}\n"
                                       f"Foreground: RGB{current_fg.Get()}")
        color_info.SetForegroundColour(wx.Colour(0, 120, 212))
        self.content_panel_sizer.Add(color_info, 0, wx.ALL, 10)
        
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        return None

