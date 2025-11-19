# -*- coding: utf-8 -*-
import wx
from abc import ABC, abstractmethod
from .enums import StepStatus


class WizardStep(ABC):
    """
    Abstract class for a wizard step.
    Developers create subclasses of this class for their steps.
    """
    
    def __init__(self, wizard_app):
        """
        Args:
            wizard_app: WizardApp instance
        """
        self.wizard_app = wizard_app
        self.content_panel = None
        self.content_panel_sizer = None
        self.status = StepStatus.PENDING
        self.process = None
    
    @abstractmethod
    def create_content(self, content_panel):
        """
        Create step content. Overridden by developer.
        
        Args:
            content_panel: wx.Panel to place step widgets in
        """
        pass
    
    @abstractmethod
    def create_process(self):
        """
        Create process for this step. Overridden by developer.
        
        Returns:
            WizardProcess or None if no process needed
        """
        pass
    
    def render(self, content_panel):
        """Render step (called by WizardApp)"""
        self.content_panel = content_panel
        
        # Clear existing content
        content_panel.DestroyChildren()
        
        # Create sizer for content
        self.content_panel_sizer = wx.BoxSizer(wx.VERTICAL)
        content_panel.SetSizer(self.content_panel_sizer)
        
        # Call create_content to let subclass populate the panel
        self.create_content(content_panel)
        
        # Create process if it exists
        self.process = self.create_process()
        if self.process:
            # Set app for process if not already set
            if not self.process.app:
                self.process.app = wx.GetApp()
            # Set callback for process completion
            self.process.state_callback = self._on_process_complete
            # Start process in separate thread
            self.status = StepStatus.RUNNING
            self.process.start()
    
    def _on_process_complete(self, success):
        """Callback called when process completes"""
        if success:
            self.status = StepStatus.SUCCESS
        else:
            self.status = StepStatus.FAILED
        
        # Notify wizard_app of status change
        if hasattr(self.wizard_app, 'on_step_status_changed'):
            self.wizard_app.on_step_status_changed(self)
    
    def can_proceed(self):
        """Whether can proceed to next step"""
        # If no process, can proceed immediately
        if not self.process:
            return True
        
        # If process completed successfully, can proceed
        return self.status == StepStatus.SUCCESS
    
    def is_failed(self):
        """Whether step completed with error"""
        return self.status == StepStatus.FAILED
