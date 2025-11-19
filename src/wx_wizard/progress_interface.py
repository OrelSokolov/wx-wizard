# -*- coding: utf-8 -*-
import time
from abc import ABC, abstractmethod


class ProgressInterface(ABC):
    """Interface for working with progress bar"""
    
    @abstractmethod
    def set_percent(self, percent):
        """Set completion percentage (0-100)"""
        pass
    
    @abstractmethod
    def set_eta(self, seconds):
        """Set remaining time (in seconds)"""
        pass
    
    @abstractmethod
    def set_elapsed_time(self, seconds):
        """Set elapsed time (in seconds)"""
        pass


class ProgressBarAdapter(ProgressInterface):
    """Adapter for wx.Gauge with additional information"""
    
    def __init__(self, progressbar, percent_label=None, eta_label=None, elapsed_label=None):
        self.progressbar = progressbar
        self.percent_label = percent_label
        self.eta_label = eta_label
        self.elapsed_label = elapsed_label
        self.start_time = time.time()
    
    def reset_start_time(self):
        """Reset start time (called at process start)"""
        self.start_time = time.time()
    
    def set_percent(self, percent):
        """Set completion percentage"""
        try:
            if self.progressbar:
                # wx.Gauge uses SetValue with range 0-100
                self.progressbar.SetValue(int(percent))
            
            if self.percent_label:
                self.percent_label.SetLabel("{}%".format(int(percent)))
        except:
            pass  # Widgets may have been destroyed
    
    def set_eta(self, seconds):
        """Set remaining time"""
        if self.eta_label:
            try:
                if seconds is not None and seconds > 0:
                    minutes = int(seconds // 60)
                    secs = int(seconds % 60)
                    self.eta_label.SetLabel("Remaining: {:02d}:{:02d}".format(minutes, secs))
                else:
                    self.eta_label.SetLabel("Remaining: --:--")
            except:
                pass  # Widget destroyed
    
    def set_elapsed_time(self, seconds):
        """Set elapsed time"""
        if self.elapsed_label:
            try:
                minutes = int(seconds // 60)
                secs = int(seconds % 60)
                self.elapsed_label.SetLabel("Elapsed: {:02d}:{:02d}".format(minutes, secs))
            except:
                pass  # Widget destroyed
    
    def get_elapsed(self):
        """Get elapsed time from start"""
        return time.time() - self.start_time

