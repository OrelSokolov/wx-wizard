# -*- coding: utf-8 -*-
"""
Example usage of wx-wizard library
"""
import sys
import os
import wx

# Add parent directory to path for development
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_dir = os.path.join(parent_dir, 'src')
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

# Add demo directory to path for imports
demo_dir = os.path.dirname(os.path.abspath(__file__))
if demo_dir not in sys.path:
    sys.path.insert(0, demo_dir)

from wx_wizard import WizardApp, WizardStep, WizardConfig, WizardProcess, ProgressBarAdapter
from wx_wizard.enums import StepStatus
from steps.theme_step import ThemeStep
from steps.configuration_step import ConfigurationStep
from steps.checkbox_step import CheckboxStep
from steps.logs_step import LogsStep


class ProgressStep(WizardStep):
    """Step with progress bar"""
    
    def __init__(self, wizard_app):
        super().__init__(wizard_app)
        self.progress_bar = None
        self.percent_label = None
        self.eta_label = None
        self.elapsed_label = None
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="Preparing")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        message = wx.StaticText(content_panel, label="Please wait...")
        self.content_panel_sizer.Add(message, 0, wx.ALL, 10)
        
        # Progress bar
        self.progress_bar = wx.Gauge(content_panel, range=100)
        self.content_panel_sizer.Add(self.progress_bar, 0, wx.EXPAND | wx.ALL, 10)
        
        # Progress info
        info_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        self.percent_label = wx.StaticText(content_panel, label="0%")
        info_sizer.Add(self.percent_label, 0, wx.LEFT | wx.TOP | wx.BOTTOM, 5)
        info_sizer.AddSpacer(15)  # Add spacing between labels
        
        self.eta_label = wx.StaticText(content_panel, label="Remaining: --:--")
        self.eta_label.SetForegroundColour(wx.Colour(128, 128, 128))
        info_sizer.Add(self.eta_label, 0, wx.LEFT | wx.TOP | wx.BOTTOM, 5)
        info_sizer.AddSpacer(15)  # Add spacing between labels
        
        self.elapsed_label = wx.StaticText(content_panel, label="Elapsed: 0:00")
        self.elapsed_label.SetForegroundColour(wx.Colour(128, 128, 128))
        info_sizer.Add(self.elapsed_label, 0, wx.LEFT | wx.TOP | wx.BOTTOM | wx.RIGHT, 5)
        
        self.content_panel_sizer.Add(info_sizer, 0, wx.ALL, 10)
        
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        if not self.progress_bar:
            return None
        
        # Create progress interface
        progress_interface = ProgressBarAdapter(
            self.progress_bar,
            self.percent_label,
            self.eta_label,
            self.elapsed_label
        )
        progress_interface.reset_start_time()
        
        # Create process
        process = ProgressProcess(progress_interface)
        return process


class ProgressProcess(WizardProcess):
    """Example process that simulates work"""
    
    def __init__(self, progress_interface):
        super().__init__(progress_interface=progress_interface)
        self.progress_interface = progress_interface
    
    def run(self):
        """Simulate work with progress updates"""
        import time
        
        total_steps = 100
        for i in range(total_steps + 1):
            if self.is_cancelled():
                return
            
            percent = (i / total_steps) * 100
            self.update_progress(percent)
            
            # Simulate work
            time.sleep(0.05)
        
        # Complete successfully
        self.set_success(True)


def main():
    app = wx.App()
    
    # Create configuration
    config = WizardConfig(
        wizard_name="wx-wizard Example",
        wizard_version="0.1.0",
        short_description="Example Wizard",
        long_description="This is an example wizard demonstrating wx-wizard capabilities."
    )
    
    # Create wizard
    wizard = WizardApp(None, config=config)
    
    # Create wizard steps (WelcomeStep and EndSuccessStep are added automatically)
    steps = [
        ThemeStep(wizard),
        ConfigurationStep(wizard),
        ProgressStep(wizard),
        CheckboxStep(wizard),
        LogsStep(wizard),
    ]
    
    # Set steps in wizard (WelcomeStep and EndSuccessStep will be added automatically)
    wizard.set_steps(steps)
    
    # Run wizard
    wizard.RunWizard()
    
    app.MainLoop()


if __name__ == "__main__":
    main()
