# -*- coding: utf-8 -*-
import wx
from ..wizard_step import WizardStep


class EndWithFailStep(WizardStep):
    """End with fail step"""
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="Error")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        title.SetForegroundColour(wx.Colour(255, 0, 0))
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        message = wx.StaticText(content_panel, label="The wizard encountered an error and could not complete.")
        message_font = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        message.SetFont(message_font)
        self.content_panel_sizer.Add(message, 0, wx.ALL, 10)
        
        # Add some spacing
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        return None

