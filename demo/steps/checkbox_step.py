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


class CheckboxStep(WizardStep):
    """Step with checkbox for error selection"""
    
    def __init__(self, wizard_app):
        super().__init__(wizard_app)
        self.error_checkbox = False
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="System Check")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        info = wx.StaticText(content_panel, 
                           label="Check the option below to simulate an error:")
        self.content_panel_sizer.Add(info, 0, wx.ALL, 10)
        
        checkbox_frame = wx.Panel(content_panel)
        checkbox_frame.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
        checkbox_sizer = wx.BoxSizer(wx.VERTICAL)
        checkbox_frame.SetSizer(checkbox_sizer)
        
        self.error_cb = wx.CheckBox(checkbox_frame, label="Trigger wizard error")
        self.error_cb.Bind(wx.EVT_CHECKBOX, lambda e: setattr(self, 'error_checkbox', e.IsChecked()))
        checkbox_sizer.Add(self.error_cb, 0, wx.ALL, 5)
        
        warning = wx.StaticText(checkbox_frame, 
                              label="(If unchecked, wizard will complete successfully)")
        warning.SetForegroundColour(wx.Colour(128, 128, 128))
        checkbox_sizer.Add(warning, 0, wx.ALL, 5)
        
        self.content_panel_sizer.Add(checkbox_frame, 0, wx.ALL, 10)
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        return None

