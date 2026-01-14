#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2023.2.3),
    on 12월 01, 2023, at 17:59
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
prefs.hardware['audioLatencyMode'] = '3'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout
from psychopy.tools import environmenttools
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER, priority)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

import psychopy.iohub as io
from psychopy.hardware import keyboard

# Run 'Before Experiment' code from code
from labquest import LabQuest
# Initialize LabQuest interface
lq = LabQuest()

lq.open()
lq.select_sensors(ch1='lq_sensor') # Configure ch1 with a LabQuest sensor











# --- Setup global variables (available in all functions) ---
# Ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# Store info about the experiment session
psychopyVersion = '2023.2.3'
expName = 're_dynamo'  # from the Builder filename that created this script
expInfo = {
    'participant': '',
    'gender': '',
    'age': '',
    'date': data.getDateStr(),  # add a simple timestamp
    'expName': expName,
    'psychopyVersion': psychopyVersion,
}


def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # temporarily remove keys which the dialog doesn't need to show
    poppedKeys = {
        'date': expInfo.pop('date', data.getDateStr()),
        'expName': expInfo.pop('expName', expName),
        'psychopyVersion': expInfo.pop('psychopyVersion', psychopyVersion),
    }
    # show participant info dialog
    dlg = gui.DlgFromDict(dictionary=expInfo, sortKeys=False, title=expName)
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # restore hidden keys
    expInfo.update(poppedKeys)
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version='',
        extraInfo=expInfo, runtimeInfo=None,
        originPath='F:\\grip\\re_dynamo_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # this outputs to the screen, not a file
    logging.console.setLevel(logging.EXP)
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log', level=logging.EXP)
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=[1920, 1080], fullscr=True, screen=0,
            winType='pyglet', allowStencil=False,
            monitor='testMonitor', color=[-1.0000, -1.0000, -1.0000], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height'
        )
        if expInfo is not None:
            # store frame rate of monitor if we can measure it
            expInfo['frameRate'] = win.getActualFrameRate()
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [-1.0000, -1.0000, -1.0000]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    win.mouseVisible = False
    win.hideMessage()
    return win


def setupInputs(expInfo, thisExp, win):
    """
    Setup whatever inputs are available (mouse, keyboard, eyetracker, etc.)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    dict
        Dictionary of input devices by name.
    """
    # --- Setup input devices ---
    inputs = {}
    ioConfig = {}
    
    # Setup iohub keyboard
    ioConfig['Keyboard'] = dict(use_keymap='psychopy')
    
    ioSession = '1'
    if 'session' in expInfo:
        ioSession = str(expInfo['session'])
    ioServer = io.launchHubServer(window=win, **ioConfig)
    eyetracker = None
    
    # create a default keyboard (e.g. to check for escape)
    defaultKeyboard = keyboard.Keyboard(backend='iohub')
    # return inputs dict
    return {
        'ioServer': ioServer,
        'defaultKeyboard': defaultKeyboard,
        'eyetracker': eyetracker,
    }

def pauseExperiment(thisExp, inputs=None, win=None, timers=[], playbackComponents=[]):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    inputs : dict
        Dictionary of input devices by name.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    playbackComponents : list, tuple
        List of any components with a `pause` method which need to be paused.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # pause any playback components
    for comp in playbackComponents:
        comp.pause()
    # prevent components from auto-drawing
    win.stashAutoDraw()
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # make sure we have a keyboard
        if inputs is None:
            inputs = {
                'defaultKeyboard': keyboard.Keyboard(backend='ioHub')
            }
        # check for quit (typically the Esc key)
        if inputs['defaultKeyboard'].getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win, inputs=inputs)
        # flip the screen
        win.flip()
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, inputs=inputs, win=win)
    # resume any playback components
    for comp in playbackComponents:
        comp.play()
    # restore auto-drawn components
    win.retrieveAutoDraw()
    # reset any timers
    for timer in timers:
        timer.reset()


def run(expInfo, thisExp, win, inputs, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    inputs : dict
        Dictionary of input devices by name.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = inputs['ioServer']
    defaultKeyboard = inputs['defaultKeyboard']
    eyetracker = inputs['eyetracker']
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "intro" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='     This block is used to measure the participant’s handgrip strength.    \n\nWhen “Ready… Set…” appears, get prepared.\n When “Squeeze!” appears, please squeeze the handgrip dynamometer with maximum force for 4 seconds.\n\n          Press the <SPACEBAR> to start the block.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "ready2" ---
    text_23 = visual.TextStim(win=win, name='text_23',
        text='Ready',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "set" ---
    text_4 = visual.TextStim(win=win, name='text_4',
        text='set',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "trial" ---
    # Run 'Begin Experiment' code from code
    # List to store median grip force values for each measurement block
    median_list = []   
    text = visual.TextStim(win=win, name='text',
        text='Squeeze!',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "blank" ---
    text_5 = visual.TextStim(win=win, name='text_5',
        text=None,
        font='Open Sans',
        pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "mvc_break" ---
    text_24 = visual.TextStim(win=win, name='text_24',
        text='         After taking a short break, \n\npress the <SPACEBAR> to begin measuring the participant’s maximum handgrip strength.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp_7 = keyboard.Keyboard()
    
    # --- Initialize components for Routine "calib_end" ---
    text_6 = visual.TextStim(win=win, name='text_6',
        text='       The handgrip strength measurement is complete. \n  \nPress the <SPACEBAR> to proceed to the handgrip practice trials.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    calib_end_key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "ga_ins" ---
    text_8 = visual.TextStim(win=win, name='text_8',
        text='  This is a practice block for squeezing the handgrip at 0%, 5%, and 40% of the participant’s maximum handgrip strength. \n \nPlease squeeze the handgrip so that the red gauge exceeds the horizontal line inside the bar.\n\n        Press the <SPACEBAR> to start the practice block.\n',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    gains_key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "ready" ---
    text_3 = visual.TextStim(win=win, name='text_3',
        text='Ready',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "pra_gauge" ---
    # Run 'Begin Experiment' code from code_4
    # Target grip-force levels as percentages of MVC (Maximum Voluntary Contraction)
    percon0=[0]
    percon5=[5]
    percon40=[40]
    
    # List of remaining conditions to practice (conditions will be removed once mastered)
    con_list=[percon0, percon5, percon40]
    
    # Accuracy logs for each condition (e.g., 1 = success, 0 = failure)
    percon0_acc=[]
    percon5_acc=[]
    percon40_acc=[]
    polygon = visual.Rect(
        win=win, name='polygon',units='deg', 
        width=(1.4, 2)[0], height=(1.4, 2)[1],
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=None, depth=-2.0, interpolate=True)
    polygon_2 = visual.Rect(
        win=win, name='polygon_2',units='deg', 
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=(0, -1), anchor='bottom-center',
        lineWidth=0.0,     colorSpace='rgb',  lineColor='white', fillColor=[1.0000, -1.0000, -1.0000],
        opacity=None, depth=-3.0, interpolate=True)
    line = visual.ShapeStim(
        win=win, name='line',units='deg', 
        size=[1,1], vertices='triangle',
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[0.6549, 0.6549, 0.6549],
        opacity=None, depth=-4.0, interpolate=True)
    text_7 = visual.TextStim(win=win, name='text_7',
        text='',
        font='Open Sans',
        units='deg', pos=(0, -1.3), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    
    # --- Initialize components for Routine "ga_feed" ---
    text_9 = visual.TextStim(win=win, name='text_9',
        text='',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "ga_blank" ---
    text_22 = visual.TextStim(win=win, name='text_22',
        text=None,
        font='Open Sans',
        pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "end2" ---
    text_10 = visual.TextStim(win=win, name='text_10',
        text='     The handgrip practice block is complete.\n\nPress the <SPACEBAR> to proceed to the main experiment.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp_2 = keyboard.Keyboard()
    
    # --- Initialize components for Routine "ins_pra" ---
    text_11 = visual.TextStim(win=win, name='text_11',
        text='             This is the practice block for the main experiment.\n\n              After “Ready” is displayed, a gauge bar will appear. \nPlease squeeze the handgrip with your left hand so that the red gauge clearly exceeds the horizontal line inside the bar.\n\n                    When the search display appears,\n             press <K> with your right index finger if the target is X, \n      and press <L> with your right middle finger if the target is N.\n\n     Press the <SPACEBAR> to start the practice block.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_3 = keyboard.Keyboard()
    
    # --- Initialize components for Routine "fix" ---
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Ready',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "pra_gauge_search" ---
    # Run 'Begin Experiment' code from code_8
    # Stimulus locations for the visual search array (6 positions arranged in a circle)
    pos_fir=[0, 2]
    pos_sec=[1.75, 1]
    pos_thi=[1.75, -1]
    pos_fou=[0, -2]
    pos_fif=[-1.75, -1]
    pos_six=[-1.75, 1]
    
    Pos_list=[pos_fir, pos_sec, pos_thi, pos_fou, pos_fif, pos_six]
    
    
    polygon_3 = visual.Rect(
        win=win, name='polygon_3',units='deg', 
        width=(1.4, 2)[0], height=(1.4, 2)[1],
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=None, depth=-2.0, interpolate=True)
    polygon_4 = visual.Rect(
        win=win, name='polygon_4',units='deg', 
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=(0, -1), anchor='bottom-center',
        lineWidth=0.0,     colorSpace='rgb',  lineColor='white', fillColor=[1.0000, -1.0000, -1.0000],
        opacity=None, depth=-3.0, interpolate=True)
    line2 = visual.ShapeStim(
        win=win, name='line2',units='deg', 
        size=[1,1], vertices='triangle',
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[0.6549, 0.6549, 0.6549],
        opacity=None, depth=-4.0, interpolate=True)
    text_13 = visual.TextStim(win=win, name='text_13',
        text='',
        font='Open Sans',
        units='deg', pos=(0, -1.3), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    pra_fix = visual.ShapeStim(
        win=win, name='pra_fix', vertices='cross',units='deg', 
        size=(0.4, 0.4),
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[0.6549, 0.6549, 0.6549],
        opacity=None, depth=-6.0, interpolate=True)
    tar = visual.ImageStim(
        win=win,
        name='tar', units='deg', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    dist = visual.ImageStim(
        win=win,
        name='dist', units='deg', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.43, 0.67),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    neu = visual.ImageStim(
        win=win,
        name='neu', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    neu_2 = visual.ImageStim(
        win=win,
        name='neu_2', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    neu_3 = visual.ImageStim(
        win=win,
        name='neu_3', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    neu_4 = visual.ImageStim(
        win=win,
        name='neu_4', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-12.0)
    neu_5 = visual.ImageStim(
        win=win,
        name='neu_5', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-13.0)
    pra_key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "pra_feed" ---
    text_14 = visual.TextStim(win=win, name='text_14',
        text='',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "blank" ---
    text_5 = visual.TextStim(win=win, name='text_5',
        text=None,
        font='Open Sans',
        pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "pra_end" ---
    text_15 = visual.TextStim(win=win, name='text_15',
        text=' The practice block for the main experiment is complete.\n\nPress the <SPACEBAR> to proceed to the main experiment.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    praend_key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "exp_ins" ---
    text_16 = visual.TextStim(win=win, name='text_16',
        text='                 This is the main experiment.\n\n               After pressing the <SPACEBAR>, a gauge bar will appear. \nPlease squeeze the handgrip with your left hand so that the red gauge exceeds the horizontal line inside the bar.\n\n                    When the search display appears,\n             press <K> with your right index finger if the target is X, \n       and press <L> with your right middle finger if the target is N.\n\n           Press the <SPACEBAR> to start the experiment.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_5 = keyboard.Keyboard()
    
    # --- Initialize components for Routine "fix" ---
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Ready',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "gauge_search" ---
    # Run 'Begin Experiment' code from gauge
    
    
    
    
    
    # Run 'Begin Experiment' code from search
    pos_fir=[0, 2]
    pos_sec=[1.75, 1]
    pos_thi=[1.75, -1]
    pos_fou=[0, -2]
    pos_fif=[-1.75, -1]
    pos_six=[-1.75, 1]
    
    Pos_list=[pos_fir, pos_sec, pos_thi, pos_fou, pos_fif, pos_six]
    
    
    polygon_5 = visual.Rect(
        win=win, name='polygon_5',units='deg', 
        width=(1.4, 2)[0], height=(1.4, 2)[1],
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=None, depth=-2.0, interpolate=True)
    polygon_6 = visual.Rect(
        win=win, name='polygon_6',units='deg', 
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=(0, -1), anchor='bottom-center',
        lineWidth=0.0,     colorSpace='rgb',  lineColor='white', fillColor=[1.0000, -1.0000, -1.0000],
        opacity=None, depth=-3.0, interpolate=True)
    line2_2 = visual.ShapeStim(
        win=win, name='line2_2',units='deg', 
        size=[1,1], vertices='triangle',
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[0.6549, 0.6549, 0.6549],
        opacity=None, depth=-4.0, interpolate=True)
    text_17 = visual.TextStim(win=win, name='text_17',
        text='',
        font='Open Sans',
        units='deg', pos=(0, -1.3), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    exp_fix = visual.ShapeStim(
        win=win, name='exp_fix', vertices='cross',units='deg', 
        size=(0.4, 0.4),
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor=[0.6549, 0.6549, 0.6549], fillColor=[0.6549, 0.6549, 0.6549],
        opacity=None, depth=-6.0, interpolate=True)
    tar_2 = visual.ImageStim(
        win=win,
        name='tar_2', units='deg', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    dist_2 = visual.ImageStim(
        win=win,
        name='dist_2', units='deg', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.43, 0.67),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    neu_6 = visual.ImageStim(
        win=win,
        name='neu_6', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    neu_7 = visual.ImageStim(
        win=win,
        name='neu_7', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    neu_8 = visual.ImageStim(
        win=win,
        name='neu_8', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    neu_9 = visual.ImageStim(
        win=win,
        name='neu_9', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-12.0)
    neu_10 = visual.ImageStim(
        win=win,
        name='neu_10', units='deg', 
        image='image/O.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], size=(0.36, 0.54),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-13.0)
    exp_key_resp = keyboard.Keyboard()
    
    # --- Initialize components for Routine "exp_feed" ---
    text_18 = visual.TextStim(win=win, name='text_18',
        text='',
        font='Open Sans',
        units='deg', pos=(0, 0), height=0.5, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "blank" ---
    text_5 = visual.TextStim(win=win, name='text_5',
        text=None,
        font='Open Sans',
        pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "break_2" ---
    text_19 = visual.TextStim(win=win, name='text_19',
        text='        One block has been completed.\n \n            Please take a sufficient break.\n\nPress the <SPACEBAR> to resume the experiment.\n',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color=[0.6549, 0.6549, 0.6549], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp_4 = keyboard.Keyboard()
    
    # --- Initialize components for Routine "exp_end" ---
    text_21 = visual.TextStim(win=win, name='text_21',
        text='         The experiment is now complete.\n\n         Thank you for your participation.',
        font='Open Sans',
        pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp_8 = keyboard.Keyboard()
    
    # create some handy timers
    if globalClock is None:
        globalClock = core.Clock()  # to track the time since experiment started
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    routineTimer = core.Clock()  # to track time remaining of each (possibly non-slip) routine
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6)
    
    # --- Prepare to start Routine "intro" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('intro.started', globalClock.getTime())
    key_resp.keys = []
    key_resp.rt = []
    _key_resp_allKeys = []
    # keep track of which components have finished
    introComponents = [text_2, key_resp]
    for thisComponent in introComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "intro" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # *key_resp* updates
        waitOnFlip = False
        
        # if key_resp is starting this frame...
        if key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp.frameNStart = frameN  # exact frame index
            key_resp.tStart = t  # local t and not account for scr refresh
            key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp.status == STARTED and not waitOnFlip:
            theseKeys = key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_allKeys.extend(theseKeys)
            if len(_key_resp_allKeys):
                key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                key_resp.rt = _key_resp_allKeys[-1].rt
                key_resp.duration = _key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in introComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "intro" ---
    for thisComponent in introComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('intro.stopped', globalClock.getTime())
    # check responses
    if key_resp.keys in ['', [], None]:  # No response was made
        key_resp.keys = None
    thisExp.addData('key_resp.keys',key_resp.keys)
    if key_resp.keys != None:  # we had a response
        thisExp.addData('key_resp.rt', key_resp.rt)
        thisExp.addData('key_resp.duration', key_resp.duration)
    thisExp.nextEntry()
    # the Routine "intro" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler(nReps=3.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=[None],
        seed=None, name='trials')
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    
    for thisTrial in trials:
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t')
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                inputs=inputs, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
        )
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "ready2" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('ready2.started', globalClock.getTime())
        # keep track of which components have finished
        ready2Components = [text_23]
        for thisComponent in ready2Components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "ready2" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_23* updates
            
            # if text_23 is starting this frame...
            if text_23.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_23.frameNStart = frameN  # exact frame index
                text_23.tStart = t  # local t and not account for scr refresh
                text_23.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_23, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_23.status = STARTED
                text_23.setAutoDraw(True)
            
            # if text_23 is active this frame...
            if text_23.status == STARTED:
                # update params
                pass
            
            # if text_23 is stopping this frame...
            if text_23.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_23.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    text_23.tStop = t  # not accounting for scr refresh
                    text_23.frameNStop = frameN  # exact frame index
                    # update status
                    text_23.status = FINISHED
                    text_23.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in ready2Components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "ready2" ---
        for thisComponent in ready2Components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('ready2.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "set" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('set.started', globalClock.getTime())
        # keep track of which components have finished
        setComponents = [text_4]
        for thisComponent in setComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "set" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_4* updates
            
            # if text_4 is starting this frame...
            if text_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_4.frameNStart = frameN  # exact frame index
                text_4.tStart = t  # local t and not account for scr refresh
                text_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_4.status = STARTED
                text_4.setAutoDraw(True)
            
            # if text_4 is active this frame...
            if text_4.status == STARTED:
                # update params
                pass
            
            # if text_4 is stopping this frame...
            if text_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_4.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_4.tStop = t  # not accounting for scr refresh
                    text_4.frameNStop = frameN  # exact frame index
                    # update status
                    text_4.status = FINISHED
                    text_4.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in setComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "set" ---
        for thisComponent in setComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('set.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "trial" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('trial.started', globalClock.getTime())
        # Run 'Begin Routine' code from code
        # List to temporarily store raw grip force samples during a measurement period
        # period in milliseconds. 
        ch1_list = []
        lq.start(5)    # period in milliseconds. 
        
        ch1_header = lq.enabled_sensor_info('ch1')
        # keep track of which components have finished
        trialComponents = [text]
        for thisComponent in trialComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trial" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code
            # Read a single grip force sample from channel 1
            # Append the sample to the list
            for x in range(3):
                ch1_measurement = lq.read('ch1')
                ch1_list.append(ch1_measurement)
            
            
            
            
            # *text* updates
            
            # if text is starting this frame...
            if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text.frameNStart = frameN  # exact frame index
                text.tStart = t  # local t and not account for scr refresh
                text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text.started')
                # update status
                text.status = STARTED
                text.setAutoDraw(True)
            
            # if text is active this frame...
            if text.status == STARTED:
                # update params
                pass
            
            # if text is stopping this frame...
            if text.status == STARTED:
                if frameN >= 239:
                    # keep track of stop time/frame for later
                    text.tStop = t  # not accounting for scr refresh
                    text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text.stopped')
                    # update status
                    text.status = FINISHED
                    text.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trial" ---
        for thisComponent in trialComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('trial.stopped', globalClock.getTime())
        # Run 'End Routine' code from code
        # Compute the median grip force value for this measurement period
        median = np.median(ch1_list)
        # Store the median value across blocks  
        median_list.append(median)
        # Number of samples collected during this routine
        n_ch1 = len(ch1_list)
        # Save raw samples and summary statistics to the PsychoPy experiment file
        thisExp.addData("ch1_list", ch1_list)
        thisExp.addData("median", median)
        thisExp.addData("n_ch1", n_ch1)
        ch1_list = []
        
        # the Routine "trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "blank" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('blank.started', globalClock.getTime())
        # keep track of which components have finished
        blankComponents = [text_5]
        for thisComponent in blankComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "blank" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_5* updates
            
            # if text_5 is starting this frame...
            if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_5.frameNStart = frameN  # exact frame index
                text_5.tStart = t  # local t and not account for scr refresh
                text_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_5.status = STARTED
                text_5.setAutoDraw(True)
            
            # if text_5 is active this frame...
            if text_5.status == STARTED:
                # update params
                pass
            
            # if text_5 is stopping this frame...
            if text_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_5.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    text_5.tStop = t  # not accounting for scr refresh
                    text_5.frameNStop = frameN  # exact frame index
                    # update status
                    text_5.status = FINISHED
                    text_5.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in blankComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "blank" ---
        for thisComponent in blankComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('blank.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "mvc_break" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('mvc_break.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_5
        breakTrials = [0, 1]
        
        if trials.thisN not in breakTrials:
            continueRoutine = False
        key_resp_7.keys = []
        key_resp_7.rt = []
        _key_resp_7_allKeys = []
        # keep track of which components have finished
        mvc_breakComponents = [text_24, key_resp_7]
        for thisComponent in mvc_breakComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "mvc_break" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_24* updates
            
            # if text_24 is starting this frame...
            if text_24.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_24.frameNStart = frameN  # exact frame index
                text_24.tStart = t  # local t and not account for scr refresh
                text_24.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_24, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_24.status = STARTED
                text_24.setAutoDraw(True)
            
            # if text_24 is active this frame...
            if text_24.status == STARTED:
                # update params
                pass
            
            # *key_resp_7* updates
            waitOnFlip = False
            
            # if key_resp_7 is starting this frame...
            if key_resp_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_7.frameNStart = frameN  # exact frame index
                key_resp_7.tStart = t  # local t and not account for scr refresh
                key_resp_7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_7.started')
                # update status
                key_resp_7.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_7.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_7.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if key_resp_7.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_7.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_7_allKeys.extend(theseKeys)
                if len(_key_resp_7_allKeys):
                    key_resp_7.keys = _key_resp_7_allKeys[-1].name  # just the last key pressed
                    key_resp_7.rt = _key_resp_7_allKeys[-1].rt
                    key_resp_7.duration = _key_resp_7_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in mvc_breakComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "mvc_break" ---
        for thisComponent in mvc_breakComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('mvc_break.stopped', globalClock.getTime())
        # check responses
        if key_resp_7.keys in ['', [], None]:  # No response was made
            key_resp_7.keys = None
        trials.addData('key_resp_7.keys',key_resp_7.keys)
        if key_resp_7.keys != None:  # we had a response
            trials.addData('key_resp_7.rt', key_resp_7.rt)
            trials.addData('key_resp_7.duration', key_resp_7.duration)
        # the Routine "mvc_break" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        thisExp.nextEntry()
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
    # completed 3.0 repeats of 'trials'
    
    
    # --- Prepare to start Routine "calib_end" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('calib_end.started', globalClock.getTime())
    # Run 'Begin Routine' code from code_2
    mean = np.mean(median_list)
    thisExp.addData("mean", mean)
    lq.stop()
    
    
    calib_end_key_resp.keys = []
    calib_end_key_resp.rt = []
    _calib_end_key_resp_allKeys = []
    # keep track of which components have finished
    calib_endComponents = [text_6, calib_end_key_resp]
    for thisComponent in calib_endComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "calib_end" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_6* updates
        
        # if text_6 is starting this frame...
        if text_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_6.frameNStart = frameN  # exact frame index
            text_6.tStart = t  # local t and not account for scr refresh
            text_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_6, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_6.status = STARTED
            text_6.setAutoDraw(True)
        
        # if text_6 is active this frame...
        if text_6.status == STARTED:
            # update params
            pass
        
        # *calib_end_key_resp* updates
        waitOnFlip = False
        
        # if calib_end_key_resp is starting this frame...
        if calib_end_key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            calib_end_key_resp.frameNStart = frameN  # exact frame index
            calib_end_key_resp.tStart = t  # local t and not account for scr refresh
            calib_end_key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(calib_end_key_resp, 'tStartRefresh')  # time at next scr refresh
            # update status
            calib_end_key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(calib_end_key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(calib_end_key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if calib_end_key_resp.status == STARTED and not waitOnFlip:
            theseKeys = calib_end_key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _calib_end_key_resp_allKeys.extend(theseKeys)
            if len(_calib_end_key_resp_allKeys):
                calib_end_key_resp.keys = _calib_end_key_resp_allKeys[-1].name  # just the last key pressed
                calib_end_key_resp.rt = _calib_end_key_resp_allKeys[-1].rt
                calib_end_key_resp.duration = _calib_end_key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in calib_endComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "calib_end" ---
    for thisComponent in calib_endComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('calib_end.stopped', globalClock.getTime())
    # Run 'End Routine' code from code_2
    median_list = []
    # check responses
    if calib_end_key_resp.keys in ['', [], None]:  # No response was made
        calib_end_key_resp.keys = None
    thisExp.addData('calib_end_key_resp.keys',calib_end_key_resp.keys)
    if calib_end_key_resp.keys != None:  # we had a response
        thisExp.addData('calib_end_key_resp.rt', calib_end_key_resp.rt)
        thisExp.addData('calib_end_key_resp.duration', calib_end_key_resp.duration)
    thisExp.nextEntry()
    # the Routine "calib_end" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "ga_ins" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('ga_ins.started', globalClock.getTime())
    gains_key_resp.keys = []
    gains_key_resp.rt = []
    _gains_key_resp_allKeys = []
    # keep track of which components have finished
    ga_insComponents = [text_8, gains_key_resp]
    for thisComponent in ga_insComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "ga_ins" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # *gains_key_resp* updates
        waitOnFlip = False
        
        # if gains_key_resp is starting this frame...
        if gains_key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            gains_key_resp.frameNStart = frameN  # exact frame index
            gains_key_resp.tStart = t  # local t and not account for scr refresh
            gains_key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(gains_key_resp, 'tStartRefresh')  # time at next scr refresh
            # update status
            gains_key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(gains_key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(gains_key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if gains_key_resp.status == STARTED and not waitOnFlip:
            theseKeys = gains_key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _gains_key_resp_allKeys.extend(theseKeys)
            if len(_gains_key_resp_allKeys):
                gains_key_resp.keys = _gains_key_resp_allKeys[-1].name  # just the last key pressed
                gains_key_resp.rt = _gains_key_resp_allKeys[-1].rt
                gains_key_resp.duration = _gains_key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in ga_insComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "ga_ins" ---
    for thisComponent in ga_insComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('ga_ins.stopped', globalClock.getTime())
    # check responses
    if gains_key_resp.keys in ['', [], None]:  # No response was made
        gains_key_resp.keys = None
    thisExp.addData('gains_key_resp.keys',gains_key_resp.keys)
    if gains_key_resp.keys != None:  # we had a response
        thisExp.addData('gains_key_resp.rt', gains_key_resp.rt)
        thisExp.addData('gains_key_resp.duration', gains_key_resp.duration)
    thisExp.nextEntry()
    # the Routine "ga_ins" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_2 = data.TrialHandler(nReps=27.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=[None],
        seed=None, name='trials_2')
    thisExp.addLoop(trials_2)  # add the loop to the experiment
    thisTrial_2 = trials_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
    if thisTrial_2 != None:
        for paramName in thisTrial_2:
            globals()[paramName] = thisTrial_2[paramName]
    
    for thisTrial_2 in trials_2:
        currentLoop = trials_2
        thisExp.timestampOnFlip(win, 'thisRow.t')
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                inputs=inputs, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
        )
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
        if thisTrial_2 != None:
            for paramName in thisTrial_2:
                globals()[paramName] = thisTrial_2[paramName]
        
        # --- Prepare to start Routine "ready" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('ready.started', globalClock.getTime())
        # keep track of which components have finished
        readyComponents = [text_3]
        for thisComponent in readyComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "ready" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_3* updates
            
            # if text_3 is starting this frame...
            if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_3.frameNStart = frameN  # exact frame index
                text_3.tStart = t  # local t and not account for scr refresh
                text_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_3.status = STARTED
                text_3.setAutoDraw(True)
            
            # if text_3 is active this frame...
            if text_3.status == STARTED:
                # update params
                pass
            
            # if text_3 is stopping this frame...
            if text_3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_3.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_3.tStop = t  # not accounting for scr refresh
                    text_3.frameNStop = frameN  # exact frame index
                    # update status
                    text_3.status = FINISHED
                    text_3.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in readyComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "ready" ---
        for thisComponent in readyComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('ready.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "pra_gauge" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('pra_gauge.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_3
        # Lists to store raw samples and derived percentage values during this routine
        gastrenghth_list=[]
        ch2_list=[]
        lq.start(5)    # period in milliseconds. 
        
        ch1_header = lq.enabled_sensor_info('ch1')
        
        
        
        
        # Run 'Begin Routine' code from code_4
        # Randomize the order of remaining conditions and select the first one for this trial
        import random
        random_con=random.sample(con_list,len(con_list)) 
        
        # Display message indicating the target percentage (0 / 5 / 40)
        message = ''
        if random_con[0] == percon0 :
            message='0'
        elif random_con[0] == percon5 :
            message='5'
        elif random_con[0] == percon40 :    
            message='40'
        
        # Set the horizontal threshold line position on the gauge for each target level 
        # (These y-values correspond to the visual location of the target line inside the gauge bar)
        if random_con[0] == percon0 :
            ga_line_pos=[[-0.7,-1],[0.7,-1]]
        elif random_con[0] == percon5 :
            ga_line_pos=[[-0.7,-0.9],[0.7,-0.9]]
        elif random_con[0] == percon40 :    
            ga_line_pos=[[-0.7,-0.2],[0.7,-0.2]]
        line.setVertices(ga_line_pos)
        text_7.setText(message)
        # keep track of which components have finished
        pra_gaugeComponents = [polygon, polygon_2, line, text_7]
        for thisComponent in pra_gaugeComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "pra_gauge" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code_3
            for x in range(3):
                ch1_measurement = lq.read('ch1')
                if ch1_measurement == None: 
                    break 
                ch2_list.append(ch1_measurement) # MVC(median) percentage
                # Convert raw value into %MVC using the participant's MVC reference (mean)
                # (mean should be computed from the MVC measurement block beforehand)
                gastrenghth = ch1_measurement*100/mean
                # Map %MVC to a y-axis position for visual feedback on the gauge
                # (scaling factor controls how strongly the gauge moves)
                yaxis = 0 + gastrenghth*0.02
                # Store derived %MVC values for summary statistics
                gastrenghth_list.append(gastrenghth)
            
            # *polygon* updates
            
            # if polygon is starting this frame...
            if polygon.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon.frameNStart = frameN  # exact frame index
                polygon.tStart = t  # local t and not account for scr refresh
                polygon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon, 'tStartRefresh')  # time at next scr refresh
                # update status
                polygon.status = STARTED
                polygon.setAutoDraw(True)
            
            # if polygon is active this frame...
            if polygon.status == STARTED:
                # update params
                pass
            
            # if polygon is stopping this frame...
            if polygon.status == STARTED:
                if frameN >= 239:
                    # keep track of stop time/frame for later
                    polygon.tStop = t  # not accounting for scr refresh
                    polygon.frameNStop = frameN  # exact frame index
                    # update status
                    polygon.status = FINISHED
                    polygon.setAutoDraw(False)
            
            # *polygon_2* updates
            
            # if polygon_2 is starting this frame...
            if polygon_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_2.frameNStart = frameN  # exact frame index
                polygon_2.tStart = t  # local t and not account for scr refresh
                polygon_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon_2.started')
                # update status
                polygon_2.status = STARTED
                polygon_2.setAutoDraw(True)
            
            # if polygon_2 is active this frame...
            if polygon_2.status == STARTED:
                # update params
                polygon_2.setSize([1.4, yaxis], log=False)
            
            # if polygon_2 is stopping this frame...
            if polygon_2.status == STARTED:
                if frameN >= 239:
                    # keep track of stop time/frame for later
                    polygon_2.tStop = t  # not accounting for scr refresh
                    polygon_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon_2.stopped')
                    # update status
                    polygon_2.status = FINISHED
                    polygon_2.setAutoDraw(False)
            
            # *line* updates
            
            # if line is starting this frame...
            if line.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                line.frameNStart = frameN  # exact frame index
                line.tStart = t  # local t and not account for scr refresh
                line.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(line, 'tStartRefresh')  # time at next scr refresh
                # update status
                line.status = STARTED
                line.setAutoDraw(True)
            
            # if line is active this frame...
            if line.status == STARTED:
                # update params
                pass
            
            # if line is stopping this frame...
            if line.status == STARTED:
                if frameN >= 239:
                    # keep track of stop time/frame for later
                    line.tStop = t  # not accounting for scr refresh
                    line.frameNStop = frameN  # exact frame index
                    # update status
                    line.status = FINISHED
                    line.setAutoDraw(False)
            
            # *text_7* updates
            
            # if text_7 is starting this frame...
            if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_7.frameNStart = frameN  # exact frame index
                text_7.tStart = t  # local t and not account for scr refresh
                text_7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_7.status = STARTED
                text_7.setAutoDraw(True)
            
            # if text_7 is active this frame...
            if text_7.status == STARTED:
                # update params
                pass
            
            # if text_7 is stopping this frame...
            if text_7.status == STARTED:
                if frameN >= 239:
                    # keep track of stop time/frame for later
                    text_7.tStop = t  # not accounting for scr refresh
                    text_7.frameNStop = frameN  # exact frame index
                    # update status
                    text_7.status = FINISHED
                    text_7.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in pra_gaugeComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pra_gauge" ---
        for thisComponent in pra_gaugeComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('pra_gauge.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_3
        ga_median = np.median(ch2_list)   # median raw grip force
        per_median = np.median(gastrenghth_list)   # median %MVC during this routine
        n_ch2 = len(ch2_list)
        # Save raw samples and summary values to the PsychoPy output file
        thisExp.addData("ch2_list", ch2_list)
        thisExp.addData("ga_median", ga_median)
        thisExp.addData("pra_gastrenghth_list", gastrenghth_list)
        thisExp.addData("per_median", per_median)
        thisExp.addData("n_ch2", n_ch2)
        ch2_list=[]
        # the Routine "pra_gauge" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "ga_feed" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('ga_feed.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_14
        message = ''
        if random_con[0] == percon0 :
            if gastrenghth_list[450:] < [5]:
                message='correct'
            else:
                message='incorrect'
        elif random_con[0] == percon5  :
            if gastrenghth_list[450:] >= [5] and gastrenghth_list[450:] < [35]:
                message='correct'
            else:
                message='incorrect'
        elif random_con[0] == percon40 :
            if gastrenghth_list[450:] >= [40] and gastrenghth_list[450:] < [70]:
                message='correct'
            else:
                message='incorrect'
        
        
        text_9.setText(message)
        # keep track of which components have finished
        ga_feedComponents = [text_9]
        for thisComponent in ga_feedComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "ga_feed" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_9* updates
            
            # if text_9 is starting this frame...
            if text_9.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_9.frameNStart = frameN  # exact frame index
                text_9.tStart = t  # local t and not account for scr refresh
                text_9.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_9, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_9.status = STARTED
                text_9.setAutoDraw(True)
            
            # if text_9 is active this frame...
            if text_9.status == STARTED:
                # update params
                pass
            
            # if text_9 is stopping this frame...
            if text_9.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_9.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_9.tStop = t  # not accounting for scr refresh
                    text_9.frameNStop = frameN  # exact frame index
                    # update status
                    text_9.status = FINISHED
                    text_9.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in ga_feedComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "ga_feed" ---
        for thisComponent in ga_feedComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('ga_feed.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_14
        grip_correct = 100
        if random_con[0]==percon0:
            if message=='correct':
                grip_correct = 1
            elif message=='incorrect':
                grip_correct = 0
            percon0_acc.append(grip_correct)
        elif random_con[0]==percon5:
            if message=='correct':
                grip_correct = 1
            elif message=='incorrect':
                grip_correct = 0
            percon5_acc.append(grip_correct)
        elif random_con[0]==percon40:
            if message=='correct':
                grip_correct = 1
            elif message=='incorrect':
                grip_correct = 0
            percon40_acc.append(grip_correct)
        
        thisExp.addData("grip_correct", grip_correct)
        prastrenghth_list=[]
        
        thisExp.addData("percon0_acc", percon0_acc)
        thisExp.addData("percon5_acc", percon5_acc)
        thisExp.addData("percon40_acc", percon40_acc)
        
        repercon0_acc = list(reversed(percon0_acc))
        repercon5_acc = list(reversed(percon5_acc))
        repercon40_acc = list(reversed(percon40_acc))
        
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "ga_blank" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('ga_blank.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_15
        if random_con[0]==percon0 and repercon0_acc[:3] == [1,1,1]:
            con_list.remove(percon0)
        elif random_con[0]==percon5 and repercon5_acc[:3] == [1,1,1]:
            con_list.remove(percon5)
        elif random_con[0]==percon40 and repercon40_acc[:3] == [1,1,1]:
            con_list.remove(percon40) 
        # If the participant has produced three correct responses for the current condition,
        # remove that condition from the remaining practice list.
        # keep track of which components have finished
        ga_blankComponents = [text_22]
        for thisComponent in ga_blankComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "ga_blank" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_22* updates
            
            # if text_22 is starting this frame...
            if text_22.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_22.frameNStart = frameN  # exact frame index
                text_22.tStart = t  # local t and not account for scr refresh
                text_22.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_22, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_22.status = STARTED
                text_22.setAutoDraw(True)
            
            # if text_22 is active this frame...
            if text_22.status == STARTED:
                # update params
                pass
            
            # if text_22 is stopping this frame...
            if text_22.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_22.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    text_22.tStop = t  # not accounting for scr refresh
                    text_22.frameNStop = frameN  # exact frame index
                    # update status
                    text_22.status = FINISHED
                    text_22.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in ga_blankComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "ga_blank" ---
        for thisComponent in ga_blankComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('ga_blank.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_15
        if con_list ==[]:
            trials_2.finished = True
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        thisExp.nextEntry()
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
    # completed 27.0 repeats of 'trials_2'
    
    
    # --- Prepare to start Routine "end2" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('end2.started', globalClock.getTime())
    # Run 'Begin Routine' code from code_6
    gastrenghth_list=[]
    lq.stop()
    key_resp_2.keys = []
    key_resp_2.rt = []
    _key_resp_2_allKeys = []
    # keep track of which components have finished
    end2Components = [text_10, key_resp_2]
    for thisComponent in end2Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "end2" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_10* updates
        
        # if text_10 is starting this frame...
        if text_10.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_10.frameNStart = frameN  # exact frame index
            text_10.tStart = t  # local t and not account for scr refresh
            text_10.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_10, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_10.status = STARTED
            text_10.setAutoDraw(True)
        
        # if text_10 is active this frame...
        if text_10.status == STARTED:
            # update params
            pass
        
        # *key_resp_2* updates
        waitOnFlip = False
        
        # if key_resp_2 is starting this frame...
        if key_resp_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_2.frameNStart = frameN  # exact frame index
            key_resp_2.tStart = t  # local t and not account for scr refresh
            key_resp_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_2, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_2.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_2.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_2.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_2.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_2_allKeys.extend(theseKeys)
            if len(_key_resp_2_allKeys):
                key_resp_2.keys = _key_resp_2_allKeys[-1].name  # just the last key pressed
                key_resp_2.rt = _key_resp_2_allKeys[-1].rt
                key_resp_2.duration = _key_resp_2_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in end2Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "end2" ---
    for thisComponent in end2Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('end2.stopped', globalClock.getTime())
    # check responses
    if key_resp_2.keys in ['', [], None]:  # No response was made
        key_resp_2.keys = None
    thisExp.addData('key_resp_2.keys',key_resp_2.keys)
    if key_resp_2.keys != None:  # we had a response
        thisExp.addData('key_resp_2.rt', key_resp_2.rt)
        thisExp.addData('key_resp_2.duration', key_resp_2.duration)
    thisExp.nextEntry()
    # the Routine "end2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "ins_pra" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('ins_pra.started', globalClock.getTime())
    key_resp_3.keys = []
    key_resp_3.rt = []
    _key_resp_3_allKeys = []
    # keep track of which components have finished
    ins_praComponents = [text_11, key_resp_3]
    for thisComponent in ins_praComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "ins_pra" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_11* updates
        
        # if text_11 is starting this frame...
        if text_11.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_11.frameNStart = frameN  # exact frame index
            text_11.tStart = t  # local t and not account for scr refresh
            text_11.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_11, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_11.status = STARTED
            text_11.setAutoDraw(True)
        
        # if text_11 is active this frame...
        if text_11.status == STARTED:
            # update params
            pass
        
        # *key_resp_3* updates
        waitOnFlip = False
        
        # if key_resp_3 is starting this frame...
        if key_resp_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_3.frameNStart = frameN  # exact frame index
            key_resp_3.tStart = t  # local t and not account for scr refresh
            key_resp_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_3, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_3.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_3.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_3.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_3.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_3.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_3_allKeys.extend(theseKeys)
            if len(_key_resp_3_allKeys):
                key_resp_3.keys = _key_resp_3_allKeys[-1].name  # just the last key pressed
                key_resp_3.rt = _key_resp_3_allKeys[-1].rt
                key_resp_3.duration = _key_resp_3_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in ins_praComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "ins_pra" ---
    for thisComponent in ins_praComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('ins_pra.stopped', globalClock.getTime())
    # check responses
    if key_resp_3.keys in ['', [], None]:  # No response was made
        key_resp_3.keys = None
    thisExp.addData('key_resp_3.keys',key_resp_3.keys)
    if key_resp_3.keys != None:  # we had a response
        thisExp.addData('key_resp_3.rt', key_resp_3.rt)
        thisExp.addData('key_resp_3.duration', key_resp_3.duration)
    thisExp.nextEntry()
    # the Routine "ins_pra" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_3 = data.TrialHandler(nReps=1.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=data.importConditions('condition_practice.xlsx'),
        seed=None, name='trials_3')
    thisExp.addLoop(trials_3)  # add the loop to the experiment
    thisTrial_3 = trials_3.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_3.rgb)
    if thisTrial_3 != None:
        for paramName in thisTrial_3:
            globals()[paramName] = thisTrial_3[paramName]
    
    for thisTrial_3 in trials_3:
        currentLoop = trials_3
        thisExp.timestampOnFlip(win, 'thisRow.t')
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                inputs=inputs, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
        )
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_3.rgb)
        if thisTrial_3 != None:
            for paramName in thisTrial_3:
                globals()[paramName] = thisTrial_3[paramName]
        
        # --- Prepare to start Routine "fix" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('fix.started', globalClock.getTime())
        # keep track of which components have finished
        fixComponents = [text_12]
        for thisComponent in fixComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_12* updates
            
            # if text_12 is starting this frame...
            if text_12.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_12.frameNStart = frameN  # exact frame index
                text_12.tStart = t  # local t and not account for scr refresh
                text_12.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_12.status = STARTED
                text_12.setAutoDraw(True)
            
            # if text_12 is active this frame...
            if text_12.status == STARTED:
                # update params
                pass
            
            # if text_12 is stopping this frame...
            if text_12.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_12.tStop = t  # not accounting for scr refresh
                    text_12.frameNStop = frameN  # exact frame index
                    # update status
                    text_12.status = FINISHED
                    text_12.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fixComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('fix.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "pra_gauge_search" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('pra_gauge_search.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_7
        # List to store grip force expressed as %MVC during the practice trial
        prastrenghth_list=[]
        # List to store raw grip sensor samples during the practice trial
        prach_list=[]
        lq.start(5)    # period in milliseconds. 
        
        ch1_header = lq.enabled_sensor_info('ch1')
        
        
        
        
        
        # Run 'Begin Routine' code from code_8
        import random
        random_pos=random.sample(Pos_list,len(Pos_list))
        
        # location
        if random_pos[0] == pos_fir:
            target_loc = 1
        elif random_pos[0]==pos_sec:
            target_loc = 2
        elif random_pos[0]==pos_thi:
            target_loc = 3
        elif random_pos[0]==pos_fou:
            target_loc = 4
        elif random_pos[0]==pos_fif:
            target_loc = 5
        elif random_pos[0]==pos_six:
            target_loc = 6
        
        message = ''
        if percen == 0 :
            message='0'
        elif percen == 5 :
            message='5'
        elif percen == 40 :    
            message='40'
        line2.setVertices(line_pos)
        text_13.setText(message)
        tar.setPos([random_pos[0]])
        tar.setImage(target)
        dist.setPos([distractor_x,distractor_y])
        dist.setImage(distractor)
        neu.setPos([random_pos[1]])
        neu_2.setPos([random_pos[2]])
        neu_3.setPos([random_pos[3]])
        neu_4.setPos([random_pos[4]])
        neu_5.setPos([random_pos[5]])
        pra_key_resp.keys = []
        pra_key_resp.rt = []
        _pra_key_resp_allKeys = []
        # keep track of which components have finished
        pra_gauge_searchComponents = [polygon_3, polygon_4, line2, text_13, pra_fix, tar, dist, neu, neu_2, neu_3, neu_4, neu_5, pra_key_resp]
        for thisComponent in pra_gauge_searchComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "pra_gauge_search" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code_7
            for x in range(3):
                ch1_measurement = lq.read('ch1')
                if ch1_measurement == None: 
                    break 
                prach_list.append(ch1_measurement) # MVC(median) percentage
                strenghth = ch1_measurement*100/mean
                yaxis = 0 + strenghth*0.02
                prastrenghth_list.append(strenghth)
            
            # *polygon_3* updates
            
            # if polygon_3 is starting this frame...
            if polygon_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_3.frameNStart = frameN  # exact frame index
                polygon_3.tStart = t  # local t and not account for scr refresh
                polygon_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_3, 'tStartRefresh')  # time at next scr refresh
                # update status
                polygon_3.status = STARTED
                polygon_3.setAutoDraw(True)
            
            # if polygon_3 is active this frame...
            if polygon_3.status == STARTED:
                # update params
                pass
            
            # if polygon_3 is stopping this frame...
            if polygon_3.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    polygon_3.tStop = t  # not accounting for scr refresh
                    polygon_3.frameNStop = frameN  # exact frame index
                    # update status
                    polygon_3.status = FINISHED
                    polygon_3.setAutoDraw(False)
            
            # *polygon_4* updates
            
            # if polygon_4 is starting this frame...
            if polygon_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_4.frameNStart = frameN  # exact frame index
                polygon_4.tStart = t  # local t and not account for scr refresh
                polygon_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_4, 'tStartRefresh')  # time at next scr refresh
                # update status
                polygon_4.status = STARTED
                polygon_4.setAutoDraw(True)
            
            # if polygon_4 is active this frame...
            if polygon_4.status == STARTED:
                # update params
                polygon_4.setSize([1.4, yaxis], log=False)
            
            # if polygon_4 is stopping this frame...
            if polygon_4.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    polygon_4.tStop = t  # not accounting for scr refresh
                    polygon_4.frameNStop = frameN  # exact frame index
                    # update status
                    polygon_4.status = FINISHED
                    polygon_4.setAutoDraw(False)
            
            # *line2* updates
            
            # if line2 is starting this frame...
            if line2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                line2.frameNStart = frameN  # exact frame index
                line2.tStart = t  # local t and not account for scr refresh
                line2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(line2, 'tStartRefresh')  # time at next scr refresh
                # update status
                line2.status = STARTED
                line2.setAutoDraw(True)
            
            # if line2 is active this frame...
            if line2.status == STARTED:
                # update params
                pass
            
            # if line2 is stopping this frame...
            if line2.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    line2.tStop = t  # not accounting for scr refresh
                    line2.frameNStop = frameN  # exact frame index
                    # update status
                    line2.status = FINISHED
                    line2.setAutoDraw(False)
            
            # *text_13* updates
            
            # if text_13 is starting this frame...
            if text_13.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_13.frameNStart = frameN  # exact frame index
                text_13.tStart = t  # local t and not account for scr refresh
                text_13.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_13, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_13.status = STARTED
                text_13.setAutoDraw(True)
            
            # if text_13 is active this frame...
            if text_13.status == STARTED:
                # update params
                pass
            
            # if text_13 is stopping this frame...
            if text_13.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    text_13.tStop = t  # not accounting for scr refresh
                    text_13.frameNStop = frameN  # exact frame index
                    # update status
                    text_13.status = FINISHED
                    text_13.setAutoDraw(False)
            
            # *pra_fix* updates
            
            # if pra_fix is starting this frame...
            if pra_fix.status == NOT_STARTED and frameN >= 180:
                # keep track of start time/frame for later
                pra_fix.frameNStart = frameN  # exact frame index
                pra_fix.tStart = t  # local t and not account for scr refresh
                pra_fix.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pra_fix, 'tStartRefresh')  # time at next scr refresh
                # update status
                pra_fix.status = STARTED
                pra_fix.setAutoDraw(True)
            
            # if pra_fix is active this frame...
            if pra_fix.status == STARTED:
                # update params
                pass
            
            # if pra_fix is stopping this frame...
            if pra_fix.status == STARTED:
                if frameN >= 360:
                    # keep track of stop time/frame for later
                    pra_fix.tStop = t  # not accounting for scr refresh
                    pra_fix.frameNStop = frameN  # exact frame index
                    # update status
                    pra_fix.status = FINISHED
                    pra_fix.setAutoDraw(False)
            
            # *tar* updates
            
            # if tar is starting this frame...
            if tar.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                tar.frameNStart = frameN  # exact frame index
                tar.tStart = t  # local t and not account for scr refresh
                tar.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(tar, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'tar.started')
                # update status
                tar.status = STARTED
                tar.setAutoDraw(True)
            
            # if tar is active this frame...
            if tar.status == STARTED:
                # update params
                pass
            
            # if tar is stopping this frame...
            if tar.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    tar.tStop = t  # not accounting for scr refresh
                    tar.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'tar.stopped')
                    # update status
                    tar.status = FINISHED
                    tar.setAutoDraw(False)
            
            # *dist* updates
            
            # if dist is starting this frame...
            if dist.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                dist.frameNStart = frameN  # exact frame index
                dist.tStart = t  # local t and not account for scr refresh
                dist.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(dist, 'tStartRefresh')  # time at next scr refresh
                # update status
                dist.status = STARTED
                dist.setAutoDraw(True)
            
            # if dist is active this frame...
            if dist.status == STARTED:
                # update params
                pass
            
            # if dist is stopping this frame...
            if dist.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    dist.tStop = t  # not accounting for scr refresh
                    dist.frameNStop = frameN  # exact frame index
                    # update status
                    dist.status = FINISHED
                    dist.setAutoDraw(False)
            
            # *neu* updates
            
            # if neu is starting this frame...
            if neu.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu.frameNStart = frameN  # exact frame index
                neu.tStart = t  # local t and not account for scr refresh
                neu.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu.status = STARTED
                neu.setAutoDraw(True)
            
            # if neu is active this frame...
            if neu.status == STARTED:
                # update params
                pass
            
            # if neu is stopping this frame...
            if neu.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu.tStop = t  # not accounting for scr refresh
                    neu.frameNStop = frameN  # exact frame index
                    # update status
                    neu.status = FINISHED
                    neu.setAutoDraw(False)
            
            # *neu_2* updates
            
            # if neu_2 is starting this frame...
            if neu_2.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_2.frameNStart = frameN  # exact frame index
                neu_2.tStart = t  # local t and not account for scr refresh
                neu_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_2, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_2.status = STARTED
                neu_2.setAutoDraw(True)
            
            # if neu_2 is active this frame...
            if neu_2.status == STARTED:
                # update params
                pass
            
            # if neu_2 is stopping this frame...
            if neu_2.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_2.tStop = t  # not accounting for scr refresh
                    neu_2.frameNStop = frameN  # exact frame index
                    # update status
                    neu_2.status = FINISHED
                    neu_2.setAutoDraw(False)
            
            # *neu_3* updates
            
            # if neu_3 is starting this frame...
            if neu_3.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_3.frameNStart = frameN  # exact frame index
                neu_3.tStart = t  # local t and not account for scr refresh
                neu_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_3, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_3.status = STARTED
                neu_3.setAutoDraw(True)
            
            # if neu_3 is active this frame...
            if neu_3.status == STARTED:
                # update params
                pass
            
            # if neu_3 is stopping this frame...
            if neu_3.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_3.tStop = t  # not accounting for scr refresh
                    neu_3.frameNStop = frameN  # exact frame index
                    # update status
                    neu_3.status = FINISHED
                    neu_3.setAutoDraw(False)
            
            # *neu_4* updates
            
            # if neu_4 is starting this frame...
            if neu_4.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_4.frameNStart = frameN  # exact frame index
                neu_4.tStart = t  # local t and not account for scr refresh
                neu_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_4, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_4.status = STARTED
                neu_4.setAutoDraw(True)
            
            # if neu_4 is active this frame...
            if neu_4.status == STARTED:
                # update params
                pass
            
            # if neu_4 is stopping this frame...
            if neu_4.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_4.tStop = t  # not accounting for scr refresh
                    neu_4.frameNStop = frameN  # exact frame index
                    # update status
                    neu_4.status = FINISHED
                    neu_4.setAutoDraw(False)
            
            # *neu_5* updates
            
            # if neu_5 is starting this frame...
            if neu_5.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_5.frameNStart = frameN  # exact frame index
                neu_5.tStart = t  # local t and not account for scr refresh
                neu_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_5, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_5.status = STARTED
                neu_5.setAutoDraw(True)
            
            # if neu_5 is active this frame...
            if neu_5.status == STARTED:
                # update params
                pass
            
            # if neu_5 is stopping this frame...
            if neu_5.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_5.tStop = t  # not accounting for scr refresh
                    neu_5.frameNStop = frameN  # exact frame index
                    # update status
                    neu_5.status = FINISHED
                    neu_5.setAutoDraw(False)
            
            # *pra_key_resp* updates
            waitOnFlip = False
            
            # if pra_key_resp is starting this frame...
            if pra_key_resp.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                pra_key_resp.frameNStart = frameN  # exact frame index
                pra_key_resp.tStart = t  # local t and not account for scr refresh
                pra_key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pra_key_resp, 'tStartRefresh')  # time at next scr refresh
                # update status
                pra_key_resp.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(pra_key_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(pra_key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if pra_key_resp is stopping this frame...
            if pra_key_resp.status == STARTED:
                if frameN >= 360:
                    # keep track of stop time/frame for later
                    pra_key_resp.tStop = t  # not accounting for scr refresh
                    pra_key_resp.frameNStop = frameN  # exact frame index
                    # update status
                    pra_key_resp.status = FINISHED
                    pra_key_resp.status = FINISHED
            if pra_key_resp.status == STARTED and not waitOnFlip:
                theseKeys = pra_key_resp.getKeys(keyList=['k','l'], ignoreKeys=["escape"], waitRelease=False)
                _pra_key_resp_allKeys.extend(theseKeys)
                if len(_pra_key_resp_allKeys):
                    pra_key_resp.keys = _pra_key_resp_allKeys[-1].name  # just the last key pressed
                    pra_key_resp.rt = _pra_key_resp_allKeys[-1].rt
                    pra_key_resp.duration = _pra_key_resp_allKeys[-1].duration
                    # was this correct?
                    if (pra_key_resp.keys == str(key_correct)) or (pra_key_resp.keys == key_correct):
                        pra_key_resp.corr = 1
                    else:
                        pra_key_resp.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in pra_gauge_searchComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pra_gauge_search" ---
        for thisComponent in pra_gauge_searchComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('pra_gauge_search.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_7
        # Median raw grip force across the trial
        pragauge_median = np.median(prach_list) 
        # Median %MVC across the trial
        prapercen_median = np.median(prastrenghth_list)
        # Median %MVC during the visual search period only
        # (Index 239 corresponds to the onset of the search phase, based on sampling and timing.)
        prasearch_percen_median = np.median(prastrenghth_list[239:])
        n_prach = len(prach_list)
        thisExp.addData("prach_list", prach_list)
        thisExp.addData("pragauge_median", pragauge_median)
        thisExp.addData("prastrenghth_list", prastrenghth_list)
        thisExp.addData("prapercen_median", prapercen_median)
        thisExp.addData("n_prach", n_prach)
        prach_list=[]
        # check responses
        if pra_key_resp.keys in ['', [], None]:  # No response was made
            pra_key_resp.keys = None
            # was no response the correct answer?!
            if str(key_correct).lower() == 'none':
               pra_key_resp.corr = 1;  # correct non-response
            else:
               pra_key_resp.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_3 (TrialHandler)
        trials_3.addData('pra_key_resp.keys',pra_key_resp.keys)
        trials_3.addData('pra_key_resp.corr', pra_key_resp.corr)
        if pra_key_resp.keys != None:  # we had a response
            trials_3.addData('pra_key_resp.rt', pra_key_resp.rt)
            trials_3.addData('pra_key_resp.duration', pra_key_resp.duration)
        # the Routine "pra_gauge_search" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "pra_feed" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('pra_feed.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_9
        # Determine feedback message based on handgrip performance and visual search accuracy.
        # Feedback depends on:
        # 1) Target grip-force level (percen: 0%, 5%, or 40% MVC)
        # 2) Whether the exerted grip force stayed within the acceptable range during the final 3/4 of the trial
        # 3) Whether the visual search response was correct
        message = ''
        if percen == 0 :
            if prastrenghth_list[len(prastrenghth_list)//4:] < [5] and pra_key_resp.corr==1:
                message='Both are correct'
            elif prastrenghth_list[len(prastrenghth_list)//4:] < [5] and pra_key_resp.corr==0:
                message='Search failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] >= [5] and pra_key_resp.corr==1:
                message='Handgrip failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] >= [5] and pra_key_resp.corr==0:
                message='Both failed'
        elif percen == 5 :
            if prastrenghth_list[len(prastrenghth_list)//4:] >= [5] and prastrenghth_list[len(prastrenghth_list)//4:] <= [35] and pra_key_resp.corr==1:
                message='Both are correct'
            elif prastrenghth_list[len(prastrenghth_list)//4:] >= [5] and prastrenghth_list[len(prastrenghth_list)//4:] <= [35] and pra_key_resp.corr==0:
                message='Search failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] > [35] and pra_key_resp.corr==1:
                message='Handgrip failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] < [5] and pra_key_resp.corr==1:
                message='Handgrip failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] > [35] and pra_key_resp.corr==0:
                message='Both failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] < [5] and pra_key_resp.corr==0:
                message='Both failed'
        elif percen == 40 :
            if prastrenghth_list[len(prastrenghth_list)//4:] >= [40] and prastrenghth_list[len(prastrenghth_list)//4:] <= [70] and pra_key_resp.corr==1:
                message='Both are correct'
            elif prastrenghth_list[len(prastrenghth_list)//4:] >= [40] and prastrenghth_list[len(prastrenghth_list)//4:] <= [70] and pra_key_resp.corr==0:
                message='Search failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] > [70] and pra_key_resp.corr==1:
                message='Handgrip failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] < [40] and pra_key_resp.corr==1:
                message='Handgrip failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] > [70] and pra_key_resp.corr==0:
                message='Both failed'
            elif prastrenghth_list[len(prastrenghth_list)//4:] < [40] and pra_key_resp.corr==0:
                message='Both failed'
        thisExp.addData("pra_message", message)
        
        
        text_14.setText(message)
        # keep track of which components have finished
        pra_feedComponents = [text_14]
        for thisComponent in pra_feedComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "pra_feed" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_14* updates
            
            # if text_14 is starting this frame...
            if text_14.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_14.frameNStart = frameN  # exact frame index
                text_14.tStart = t  # local t and not account for scr refresh
                text_14.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_14, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_14.status = STARTED
                text_14.setAutoDraw(True)
            
            # if text_14 is active this frame...
            if text_14.status == STARTED:
                # update params
                pass
            
            # if text_14 is stopping this frame...
            if text_14.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_14.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_14.tStop = t  # not accounting for scr refresh
                    text_14.frameNStop = frameN  # exact frame index
                    # update status
                    text_14.status = FINISHED
                    text_14.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in pra_feedComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pra_feed" ---
        for thisComponent in pra_feedComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('pra_feed.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_9
        pragrip_correct = 100
        if message=='Both are correct':
            pragrip_correct = 1
        elif message=='Search failed':
            pragrip_correct = 1
        elif message=='Handgrip failed':
            pragrip_correct = 0
        elif message=='Both failed':
            pragrip_correct = 0
        
        thisExp.addData("pragrip_correct", pragrip_correct)
        prastrenghth_list=[]
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "blank" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('blank.started', globalClock.getTime())
        # keep track of which components have finished
        blankComponents = [text_5]
        for thisComponent in blankComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "blank" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_5* updates
            
            # if text_5 is starting this frame...
            if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_5.frameNStart = frameN  # exact frame index
                text_5.tStart = t  # local t and not account for scr refresh
                text_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_5.status = STARTED
                text_5.setAutoDraw(True)
            
            # if text_5 is active this frame...
            if text_5.status == STARTED:
                # update params
                pass
            
            # if text_5 is stopping this frame...
            if text_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_5.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    text_5.tStop = t  # not accounting for scr refresh
                    text_5.frameNStop = frameN  # exact frame index
                    # update status
                    text_5.status = FINISHED
                    text_5.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in blankComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "blank" ---
        for thisComponent in blankComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('blank.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        thisExp.nextEntry()
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
    # completed 1.0 repeats of 'trials_3'
    
    
    # --- Prepare to start Routine "pra_end" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('pra_end.started', globalClock.getTime())
    # Run 'Begin Routine' code from code_10
    prastrenghth_list=[]
    lq.stop()
    praend_key_resp.keys = []
    praend_key_resp.rt = []
    _praend_key_resp_allKeys = []
    # keep track of which components have finished
    pra_endComponents = [text_15, praend_key_resp]
    for thisComponent in pra_endComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "pra_end" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_15* updates
        
        # if text_15 is starting this frame...
        if text_15.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_15.frameNStart = frameN  # exact frame index
            text_15.tStart = t  # local t and not account for scr refresh
            text_15.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_15, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_15.status = STARTED
            text_15.setAutoDraw(True)
        
        # if text_15 is active this frame...
        if text_15.status == STARTED:
            # update params
            pass
        
        # *praend_key_resp* updates
        waitOnFlip = False
        
        # if praend_key_resp is starting this frame...
        if praend_key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            praend_key_resp.frameNStart = frameN  # exact frame index
            praend_key_resp.tStart = t  # local t and not account for scr refresh
            praend_key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(praend_key_resp, 'tStartRefresh')  # time at next scr refresh
            # update status
            praend_key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(praend_key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(praend_key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if praend_key_resp.status == STARTED and not waitOnFlip:
            theseKeys = praend_key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _praend_key_resp_allKeys.extend(theseKeys)
            if len(_praend_key_resp_allKeys):
                praend_key_resp.keys = _praend_key_resp_allKeys[-1].name  # just the last key pressed
                praend_key_resp.rt = _praend_key_resp_allKeys[-1].rt
                praend_key_resp.duration = _praend_key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in pra_endComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "pra_end" ---
    for thisComponent in pra_endComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('pra_end.stopped', globalClock.getTime())
    # check responses
    if praend_key_resp.keys in ['', [], None]:  # No response was made
        praend_key_resp.keys = None
    thisExp.addData('praend_key_resp.keys',praend_key_resp.keys)
    if praend_key_resp.keys != None:  # we had a response
        thisExp.addData('praend_key_resp.rt', praend_key_resp.rt)
        thisExp.addData('praend_key_resp.duration', praend_key_resp.duration)
    thisExp.nextEntry()
    # the Routine "pra_end" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "exp_ins" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('exp_ins.started', globalClock.getTime())
    key_resp_5.keys = []
    key_resp_5.rt = []
    _key_resp_5_allKeys = []
    # keep track of which components have finished
    exp_insComponents = [text_16, key_resp_5]
    for thisComponent in exp_insComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "exp_ins" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_16* updates
        
        # if text_16 is starting this frame...
        if text_16.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_16.frameNStart = frameN  # exact frame index
            text_16.tStart = t  # local t and not account for scr refresh
            text_16.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_16, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_16.status = STARTED
            text_16.setAutoDraw(True)
        
        # if text_16 is active this frame...
        if text_16.status == STARTED:
            # update params
            pass
        
        # *key_resp_5* updates
        waitOnFlip = False
        
        # if key_resp_5 is starting this frame...
        if key_resp_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_5.frameNStart = frameN  # exact frame index
            key_resp_5.tStart = t  # local t and not account for scr refresh
            key_resp_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_5, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_5.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_5.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_5.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_5.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_5.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_5_allKeys.extend(theseKeys)
            if len(_key_resp_5_allKeys):
                key_resp_5.keys = _key_resp_5_allKeys[-1].name  # just the last key pressed
                key_resp_5.rt = _key_resp_5_allKeys[-1].rt
                key_resp_5.duration = _key_resp_5_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in exp_insComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "exp_ins" ---
    for thisComponent in exp_insComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('exp_ins.stopped', globalClock.getTime())
    # check responses
    if key_resp_5.keys in ['', [], None]:  # No response was made
        key_resp_5.keys = None
    thisExp.addData('key_resp_5.keys',key_resp_5.keys)
    if key_resp_5.keys != None:  # we had a response
        thisExp.addData('key_resp_5.rt', key_resp_5.rt)
        thisExp.addData('key_resp_5.duration', key_resp_5.duration)
    thisExp.nextEntry()
    # the Routine "exp_ins" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_4 = data.TrialHandler(nReps=1.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=data.importConditions('condition.xlsx'),
        seed=None, name='trials_4')
    thisExp.addLoop(trials_4)  # add the loop to the experiment
    thisTrial_4 = trials_4.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_4.rgb)
    if thisTrial_4 != None:
        for paramName in thisTrial_4:
            globals()[paramName] = thisTrial_4[paramName]
    
    for thisTrial_4 in trials_4:
        currentLoop = trials_4
        thisExp.timestampOnFlip(win, 'thisRow.t')
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                inputs=inputs, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
        )
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_4.rgb)
        if thisTrial_4 != None:
            for paramName in thisTrial_4:
                globals()[paramName] = thisTrial_4[paramName]
        
        # --- Prepare to start Routine "fix" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('fix.started', globalClock.getTime())
        # keep track of which components have finished
        fixComponents = [text_12]
        for thisComponent in fixComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_12* updates
            
            # if text_12 is starting this frame...
            if text_12.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_12.frameNStart = frameN  # exact frame index
                text_12.tStart = t  # local t and not account for scr refresh
                text_12.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_12.status = STARTED
                text_12.setAutoDraw(True)
            
            # if text_12 is active this frame...
            if text_12.status == STARTED:
                # update params
                pass
            
            # if text_12 is stopping this frame...
            if text_12.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_12.tStop = t  # not accounting for scr refresh
                    text_12.frameNStop = frameN  # exact frame index
                    # update status
                    text_12.status = FINISHED
                    text_12.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fixComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('fix.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "gauge_search" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('gauge_search.started', globalClock.getTime())
        # Run 'Begin Routine' code from gauge
        strenghth_list=[] # List to store grip-force values expressed as percentage of MVC
        ch_list=[]
        lq.start(5)    # period in milliseconds. 
        
        ch1_header = lq.enabled_sensor_info('ch1')
        # Run 'Begin Routine' code from search
        import random
        random_pos=random.sample(Pos_list,len(Pos_list))
        
        # location
        if random_pos[0] == pos_fir:
            target_loc = 1
        elif random_pos[0]==pos_sec:
            target_loc = 2
        elif random_pos[0]==pos_thi:
            target_loc = 3
        elif random_pos[0]==pos_fou:
            target_loc = 4
        elif random_pos[0]==pos_fif:
            target_loc = 5
        elif random_pos[0]==pos_six:
            target_loc = 6
        
        message = ''
        if percen == 0 :
            message='0'
        elif percen == 5 :
            message='5'
        elif percen == 40 :    
            message='40'
        line2_2.setVertices(line_pos)
        text_17.setText(message)
        tar_2.setPos([random_pos[0]])
        tar_2.setImage(target)
        dist_2.setPos([distractor_x,distractor_y])
        dist_2.setImage(distractor)
        neu_6.setPos([random_pos[1]])
        neu_7.setPos([random_pos[2]])
        neu_8.setPos([random_pos[3]])
        neu_9.setPos([random_pos[4]])
        neu_10.setPos([random_pos[5]])
        exp_key_resp.keys = []
        exp_key_resp.rt = []
        _exp_key_resp_allKeys = []
        # keep track of which components have finished
        gauge_searchComponents = [polygon_5, polygon_6, line2_2, text_17, exp_fix, tar_2, dist_2, neu_6, neu_7, neu_8, neu_9, neu_10, exp_key_resp]
        for thisComponent in gauge_searchComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "gauge_search" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from gauge
            for x in range(3):
                ch1_measurement = lq.read('ch1')
                if ch1_measurement == None: 
                    break 
                ch_list.append(ch1_measurement) # MVC(median) percentage
                strenghth = ch1_measurement*100/mean
                yaxis = 0 + strenghth*0.02
                strenghth_list.append(strenghth)
            
            # *polygon_5* updates
            
            # if polygon_5 is starting this frame...
            if polygon_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_5.frameNStart = frameN  # exact frame index
                polygon_5.tStart = t  # local t and not account for scr refresh
                polygon_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_5, 'tStartRefresh')  # time at next scr refresh
                # update status
                polygon_5.status = STARTED
                polygon_5.setAutoDraw(True)
            
            # if polygon_5 is active this frame...
            if polygon_5.status == STARTED:
                # update params
                pass
            
            # if polygon_5 is stopping this frame...
            if polygon_5.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    polygon_5.tStop = t  # not accounting for scr refresh
                    polygon_5.frameNStop = frameN  # exact frame index
                    # update status
                    polygon_5.status = FINISHED
                    polygon_5.setAutoDraw(False)
            
            # *polygon_6* updates
            
            # if polygon_6 is starting this frame...
            if polygon_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_6.frameNStart = frameN  # exact frame index
                polygon_6.tStart = t  # local t and not account for scr refresh
                polygon_6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_6, 'tStartRefresh')  # time at next scr refresh
                # update status
                polygon_6.status = STARTED
                polygon_6.setAutoDraw(True)
            
            # if polygon_6 is active this frame...
            if polygon_6.status == STARTED:
                # update params
                polygon_6.setSize([1.4, yaxis], log=False)
            
            # if polygon_6 is stopping this frame...
            if polygon_6.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    polygon_6.tStop = t  # not accounting for scr refresh
                    polygon_6.frameNStop = frameN  # exact frame index
                    # update status
                    polygon_6.status = FINISHED
                    polygon_6.setAutoDraw(False)
            
            # *line2_2* updates
            
            # if line2_2 is starting this frame...
            if line2_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                line2_2.frameNStart = frameN  # exact frame index
                line2_2.tStart = t  # local t and not account for scr refresh
                line2_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(line2_2, 'tStartRefresh')  # time at next scr refresh
                # update status
                line2_2.status = STARTED
                line2_2.setAutoDraw(True)
            
            # if line2_2 is active this frame...
            if line2_2.status == STARTED:
                # update params
                pass
            
            # if line2_2 is stopping this frame...
            if line2_2.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    line2_2.tStop = t  # not accounting for scr refresh
                    line2_2.frameNStop = frameN  # exact frame index
                    # update status
                    line2_2.status = FINISHED
                    line2_2.setAutoDraw(False)
            
            # *text_17* updates
            
            # if text_17 is starting this frame...
            if text_17.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_17.frameNStart = frameN  # exact frame index
                text_17.tStart = t  # local t and not account for scr refresh
                text_17.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_17, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_17.status = STARTED
                text_17.setAutoDraw(True)
            
            # if text_17 is active this frame...
            if text_17.status == STARTED:
                # update params
                pass
            
            # if text_17 is stopping this frame...
            if text_17.status == STARTED:
                if frameN >= 179:
                    # keep track of stop time/frame for later
                    text_17.tStop = t  # not accounting for scr refresh
                    text_17.frameNStop = frameN  # exact frame index
                    # update status
                    text_17.status = FINISHED
                    text_17.setAutoDraw(False)
            
            # *exp_fix* updates
            
            # if exp_fix is starting this frame...
            if exp_fix.status == NOT_STARTED and frameN >= 180:
                # keep track of start time/frame for later
                exp_fix.frameNStart = frameN  # exact frame index
                exp_fix.tStart = t  # local t and not account for scr refresh
                exp_fix.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(exp_fix, 'tStartRefresh')  # time at next scr refresh
                # update status
                exp_fix.status = STARTED
                exp_fix.setAutoDraw(True)
            
            # if exp_fix is active this frame...
            if exp_fix.status == STARTED:
                # update params
                pass
            
            # if exp_fix is stopping this frame...
            if exp_fix.status == STARTED:
                if frameN >= 360:
                    # keep track of stop time/frame for later
                    exp_fix.tStop = t  # not accounting for scr refresh
                    exp_fix.frameNStop = frameN  # exact frame index
                    # update status
                    exp_fix.status = FINISHED
                    exp_fix.setAutoDraw(False)
            
            # *tar_2* updates
            
            # if tar_2 is starting this frame...
            if tar_2.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                tar_2.frameNStart = frameN  # exact frame index
                tar_2.tStart = t  # local t and not account for scr refresh
                tar_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(tar_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'tar_2.started')
                # update status
                tar_2.status = STARTED
                tar_2.setAutoDraw(True)
            
            # if tar_2 is active this frame...
            if tar_2.status == STARTED:
                # update params
                pass
            
            # if tar_2 is stopping this frame...
            if tar_2.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    tar_2.tStop = t  # not accounting for scr refresh
                    tar_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'tar_2.stopped')
                    # update status
                    tar_2.status = FINISHED
                    tar_2.setAutoDraw(False)
            
            # *dist_2* updates
            
            # if dist_2 is starting this frame...
            if dist_2.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                dist_2.frameNStart = frameN  # exact frame index
                dist_2.tStart = t  # local t and not account for scr refresh
                dist_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(dist_2, 'tStartRefresh')  # time at next scr refresh
                # update status
                dist_2.status = STARTED
                dist_2.setAutoDraw(True)
            
            # if dist_2 is active this frame...
            if dist_2.status == STARTED:
                # update params
                pass
            
            # if dist_2 is stopping this frame...
            if dist_2.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    dist_2.tStop = t  # not accounting for scr refresh
                    dist_2.frameNStop = frameN  # exact frame index
                    # update status
                    dist_2.status = FINISHED
                    dist_2.setAutoDraw(False)
            
            # *neu_6* updates
            
            # if neu_6 is starting this frame...
            if neu_6.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_6.frameNStart = frameN  # exact frame index
                neu_6.tStart = t  # local t and not account for scr refresh
                neu_6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_6, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_6.status = STARTED
                neu_6.setAutoDraw(True)
            
            # if neu_6 is active this frame...
            if neu_6.status == STARTED:
                # update params
                pass
            
            # if neu_6 is stopping this frame...
            if neu_6.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_6.tStop = t  # not accounting for scr refresh
                    neu_6.frameNStop = frameN  # exact frame index
                    # update status
                    neu_6.status = FINISHED
                    neu_6.setAutoDraw(False)
            
            # *neu_7* updates
            
            # if neu_7 is starting this frame...
            if neu_7.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_7.frameNStart = frameN  # exact frame index
                neu_7.tStart = t  # local t and not account for scr refresh
                neu_7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_7, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_7.status = STARTED
                neu_7.setAutoDraw(True)
            
            # if neu_7 is active this frame...
            if neu_7.status == STARTED:
                # update params
                pass
            
            # if neu_7 is stopping this frame...
            if neu_7.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_7.tStop = t  # not accounting for scr refresh
                    neu_7.frameNStop = frameN  # exact frame index
                    # update status
                    neu_7.status = FINISHED
                    neu_7.setAutoDraw(False)
            
            # *neu_8* updates
            
            # if neu_8 is starting this frame...
            if neu_8.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_8.frameNStart = frameN  # exact frame index
                neu_8.tStart = t  # local t and not account for scr refresh
                neu_8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_8, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_8.status = STARTED
                neu_8.setAutoDraw(True)
            
            # if neu_8 is active this frame...
            if neu_8.status == STARTED:
                # update params
                pass
            
            # if neu_8 is stopping this frame...
            if neu_8.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_8.tStop = t  # not accounting for scr refresh
                    neu_8.frameNStop = frameN  # exact frame index
                    # update status
                    neu_8.status = FINISHED
                    neu_8.setAutoDraw(False)
            
            # *neu_9* updates
            
            # if neu_9 is starting this frame...
            if neu_9.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_9.frameNStart = frameN  # exact frame index
                neu_9.tStart = t  # local t and not account for scr refresh
                neu_9.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_9, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_9.status = STARTED
                neu_9.setAutoDraw(True)
            
            # if neu_9 is active this frame...
            if neu_9.status == STARTED:
                # update params
                pass
            
            # if neu_9 is stopping this frame...
            if neu_9.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_9.tStop = t  # not accounting for scr refresh
                    neu_9.frameNStop = frameN  # exact frame index
                    # update status
                    neu_9.status = FINISHED
                    neu_9.setAutoDraw(False)
            
            # *neu_10* updates
            
            # if neu_10 is starting this frame...
            if neu_10.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                neu_10.frameNStart = frameN  # exact frame index
                neu_10.tStart = t  # local t and not account for scr refresh
                neu_10.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(neu_10, 'tStartRefresh')  # time at next scr refresh
                # update status
                neu_10.status = STARTED
                neu_10.setAutoDraw(True)
            
            # if neu_10 is active this frame...
            if neu_10.status == STARTED:
                # update params
                pass
            
            # if neu_10 is stopping this frame...
            if neu_10.status == STARTED:
                if frameN >= 252:
                    # keep track of stop time/frame for later
                    neu_10.tStop = t  # not accounting for scr refresh
                    neu_10.frameNStop = frameN  # exact frame index
                    # update status
                    neu_10.status = FINISHED
                    neu_10.setAutoDraw(False)
            
            # *exp_key_resp* updates
            waitOnFlip = False
            
            # if exp_key_resp is starting this frame...
            if exp_key_resp.status == NOT_STARTED and frameN >= 240:
                # keep track of start time/frame for later
                exp_key_resp.frameNStart = frameN  # exact frame index
                exp_key_resp.tStart = t  # local t and not account for scr refresh
                exp_key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(exp_key_resp, 'tStartRefresh')  # time at next scr refresh
                # update status
                exp_key_resp.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(exp_key_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(exp_key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if exp_key_resp is stopping this frame...
            if exp_key_resp.status == STARTED:
                if frameN >= 360:
                    # keep track of stop time/frame for later
                    exp_key_resp.tStop = t  # not accounting for scr refresh
                    exp_key_resp.frameNStop = frameN  # exact frame index
                    # update status
                    exp_key_resp.status = FINISHED
                    exp_key_resp.status = FINISHED
            if exp_key_resp.status == STARTED and not waitOnFlip:
                theseKeys = exp_key_resp.getKeys(keyList=['k','l'], ignoreKeys=["escape"], waitRelease=False)
                _exp_key_resp_allKeys.extend(theseKeys)
                if len(_exp_key_resp_allKeys):
                    exp_key_resp.keys = _exp_key_resp_allKeys[-1].name  # just the last key pressed
                    exp_key_resp.rt = _exp_key_resp_allKeys[-1].rt
                    exp_key_resp.duration = _exp_key_resp_allKeys[-1].duration
                    # was this correct?
                    if (exp_key_resp.keys == str(key_correct)) or (exp_key_resp.keys == key_correct):
                        exp_key_resp.corr = 1
                    else:
                        exp_key_resp.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in gauge_searchComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "gauge_search" ---
        for thisComponent in gauge_searchComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('gauge_search.stopped', globalClock.getTime())
        # Run 'End Routine' code from gauge
        # Median raw grip force across the trial
        gauge_median = np.median(ch_list)
        # Median %MVC across the trial
        percen_median = np.median(strenghth_list) 
        # Median %MVC during the visual search period only
        # (Index 239 corresponds to the onset of the search phase, based on sampling and timing.)
        search_percen_median = np.median(strenghth_list[239:])
        n_expch = len(ch_list)
        thisExp.addData("ch_list", ch_list)
        thisExp.addData("gauge_median", gauge_median)
        thisExp.addData("strenghth_list", strenghth_list)
        thisExp.addData("percen_median", percen_median)
        thisExp.addData("n_expch", n_expch)
        ch_list=[]
        # check responses
        if exp_key_resp.keys in ['', [], None]:  # No response was made
            exp_key_resp.keys = None
            # was no response the correct answer?!
            if str(key_correct).lower() == 'none':
               exp_key_resp.corr = 1;  # correct non-response
            else:
               exp_key_resp.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_4 (TrialHandler)
        trials_4.addData('exp_key_resp.keys',exp_key_resp.keys)
        trials_4.addData('exp_key_resp.corr', exp_key_resp.corr)
        if exp_key_resp.keys != None:  # we had a response
            trials_4.addData('exp_key_resp.rt', exp_key_resp.rt)
            trials_4.addData('exp_key_resp.duration', exp_key_resp.duration)
        # the Routine "gauge_search" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "exp_feed" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('exp_feed.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_11
        message = ''
        if percen == 0 :
            if strenghth_list[len(strenghth_list)//4:] < [5] and exp_key_resp.corr==1:
                message='Both are correct'
            elif strenghth_list[len(strenghth_list)//4:] < [5] and exp_key_resp.corr==0:
                message='Search failed'
            elif strenghth_list[len(strenghth_list)//4:] >= [5] and exp_key_resp.corr==1:
                message='Handgrip failed'
            elif strenghth_list[len(strenghth_list)//4:] >= [5] and exp_key_resp.corr==0:
                message='Both failed'
        elif percen == 5 :
            if strenghth_list[len(strenghth_list)//4:] >= [5] and strenghth_list[len(strenghth_list)//4:] <= [35] and exp_key_resp.corr==1:
                message='Both are correct'
            elif strenghth_list[len(strenghth_list)//4:] >= [5] and strenghth_list[len(strenghth_list)//4:] <= [35] and exp_key_resp.corr==0:
                message='Search failed'
            elif strenghth_list[len(strenghth_list)//4:] > [35] and exp_key_resp.corr==1:
                message='Handgrip failed'
            elif strenghth_list[len(strenghth_list)//4:] < [5] and exp_key_resp.corr==1:
                message='Handgrip failed'
            elif strenghth_list[len(strenghth_list)//4:] > [35] and exp_key_resp.corr==0:
                message='Both failed'
            elif strenghth_list[len(strenghth_list)//4:] < [5] and exp_key_resp.corr==0:
                message='Both failed'
        elif percen == 40 :
            if strenghth_list[len(strenghth_list)//4:] >= [40] and strenghth_list[len(strenghth_list)//4:] <= [70] and exp_key_resp.corr==1:
                message='Both are correct'
            elif strenghth_list[len(strenghth_list)//4:] >= [40] and strenghth_list[len(strenghth_list)//4:] <= [70] and exp_key_resp.corr==0:
                message='Search failed'
            elif strenghth_list[len(strenghth_list)//4:] > [70] and exp_key_resp.corr==1:
                message='Handgrip failed'
            elif strenghth_list[len(strenghth_list)//4:] < [40] and exp_key_resp.corr==1:
                message='Handgrip failed'
            elif strenghth_list[len(strenghth_list)//4:] > [70] and exp_key_resp.corr==0:
                message='Both failed'
            elif strenghth_list[len(strenghth_list)//4:] < [40] and exp_key_resp.corr==0:
                message='Both failed'
        thisExp.addData("exp_message", message)
        
        
        text_18.setText(message)
        # keep track of which components have finished
        exp_feedComponents = [text_18]
        for thisComponent in exp_feedComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "exp_feed" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_18* updates
            
            # if text_18 is starting this frame...
            if text_18.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_18.frameNStart = frameN  # exact frame index
                text_18.tStart = t  # local t and not account for scr refresh
                text_18.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_18, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_18.status = STARTED
                text_18.setAutoDraw(True)
            
            # if text_18 is active this frame...
            if text_18.status == STARTED:
                # update params
                pass
            
            # if text_18 is stopping this frame...
            if text_18.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_18.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_18.tStop = t  # not accounting for scr refresh
                    text_18.frameNStop = frameN  # exact frame index
                    # update status
                    text_18.status = FINISHED
                    text_18.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in exp_feedComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "exp_feed" ---
        for thisComponent in exp_feedComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('exp_feed.stopped', globalClock.getTime())
        # Run 'End Routine' code from code_11
        expgrip_correct = 100
        if message=='Both are correct':
            expgrip_correct = 1
        elif message=='Search failed':
            expgrip_correct = 1
        elif message=='Handgrip failed':
            expgrip_correct = 0
        elif message=='Both failed':
            expgrip_correct = 0
        
        thisExp.addData("expgrip_correct", expgrip_correct)
        strenghth_list=[]
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "blank" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('blank.started', globalClock.getTime())
        # keep track of which components have finished
        blankComponents = [text_5]
        for thisComponent in blankComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "blank" ---
        routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_5* updates
            
            # if text_5 is starting this frame...
            if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_5.frameNStart = frameN  # exact frame index
                text_5.tStart = t  # local t and not account for scr refresh
                text_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_5.status = STARTED
                text_5.setAutoDraw(True)
            
            # if text_5 is active this frame...
            if text_5.status == STARTED:
                # update params
                pass
            
            # if text_5 is stopping this frame...
            if text_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_5.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    text_5.tStop = t  # not accounting for scr refresh
                    text_5.frameNStop = frameN  # exact frame index
                    # update status
                    text_5.status = FINISHED
                    text_5.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in blankComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "blank" ---
        for thisComponent in blankComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('blank.stopped', globalClock.getTime())
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if routineForceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "break_2" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('break_2.started', globalClock.getTime())
        # Run 'Begin Routine' code from code_12
        breakTrials = [23, 47, 71, 95, 119]
        
        if trials_4.thisN not in breakTrials:
            continueRoutine = False
        key_resp_4.keys = []
        key_resp_4.rt = []
        _key_resp_4_allKeys = []
        # keep track of which components have finished
        break_2Components = [text_19, key_resp_4]
        for thisComponent in break_2Components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "break_2" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_19* updates
            
            # if text_19 is starting this frame...
            if text_19.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_19.frameNStart = frameN  # exact frame index
                text_19.tStart = t  # local t and not account for scr refresh
                text_19.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_19, 'tStartRefresh')  # time at next scr refresh
                # update status
                text_19.status = STARTED
                text_19.setAutoDraw(True)
            
            # if text_19 is active this frame...
            if text_19.status == STARTED:
                # update params
                pass
            
            # *key_resp_4* updates
            waitOnFlip = False
            
            # if key_resp_4 is starting this frame...
            if key_resp_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_4.frameNStart = frameN  # exact frame index
                key_resp_4.tStart = t  # local t and not account for scr refresh
                key_resp_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_4, 'tStartRefresh')  # time at next scr refresh
                # update status
                key_resp_4.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_4.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if key_resp_4.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_4.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_4_allKeys.extend(theseKeys)
                if len(_key_resp_4_allKeys):
                    key_resp_4.keys = _key_resp_4_allKeys[-1].name  # just the last key pressed
                    key_resp_4.rt = _key_resp_4_allKeys[-1].rt
                    key_resp_4.duration = _key_resp_4_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in break_2Components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "break_2" ---
        for thisComponent in break_2Components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('break_2.stopped', globalClock.getTime())
        # check responses
        if key_resp_4.keys in ['', [], None]:  # No response was made
            key_resp_4.keys = None
        trials_4.addData('key_resp_4.keys',key_resp_4.keys)
        if key_resp_4.keys != None:  # we had a response
            trials_4.addData('key_resp_4.rt', key_resp_4.rt)
            trials_4.addData('key_resp_4.duration', key_resp_4.duration)
        # the Routine "break_2" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        thisExp.nextEntry()
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
    # completed 1.0 repeats of 'trials_4'
    
    
    # --- Prepare to start Routine "exp_end" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('exp_end.started', globalClock.getTime())
    # Run 'Begin Routine' code from code_13
    strenghth_list=[]
    lq.stop()
    key_resp_8.keys = []
    key_resp_8.rt = []
    _key_resp_8_allKeys = []
    # keep track of which components have finished
    exp_endComponents = [text_21, key_resp_8]
    for thisComponent in exp_endComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "exp_end" ---
    routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 5.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_21* updates
        
        # if text_21 is starting this frame...
        if text_21.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_21.frameNStart = frameN  # exact frame index
            text_21.tStart = t  # local t and not account for scr refresh
            text_21.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_21, 'tStartRefresh')  # time at next scr refresh
            # update status
            text_21.status = STARTED
            text_21.setAutoDraw(True)
        
        # if text_21 is active this frame...
        if text_21.status == STARTED:
            # update params
            pass
        
        # if text_21 is stopping this frame...
        if text_21.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_21.tStartRefresh + 5-frameTolerance:
                # keep track of stop time/frame for later
                text_21.tStop = t  # not accounting for scr refresh
                text_21.frameNStop = frameN  # exact frame index
                # update status
                text_21.status = FINISHED
                text_21.setAutoDraw(False)
        
        # *key_resp_8* updates
        waitOnFlip = False
        
        # if key_resp_8 is starting this frame...
        if key_resp_8.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_8.frameNStart = frameN  # exact frame index
            key_resp_8.tStart = t  # local t and not account for scr refresh
            key_resp_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_8, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_8.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_8.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_8.clearEvents, eventType='keyboard')  # clear events on next screen flip
        
        # if key_resp_8 is stopping this frame...
        if key_resp_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > key_resp_8.tStartRefresh + 5-frameTolerance:
                # keep track of stop time/frame for later
                key_resp_8.tStop = t  # not accounting for scr refresh
                key_resp_8.frameNStop = frameN  # exact frame index
                # update status
                key_resp_8.status = FINISHED
                key_resp_8.status = FINISHED
        if key_resp_8.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_8.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_8_allKeys.extend(theseKeys)
            if len(_key_resp_8_allKeys):
                key_resp_8.keys = _key_resp_8_allKeys[-1].name  # just the last key pressed
                key_resp_8.rt = _key_resp_8_allKeys[-1].rt
                key_resp_8.duration = _key_resp_8_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in exp_endComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "exp_end" ---
    for thisComponent in exp_endComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('exp_end.stopped', globalClock.getTime())
    # check responses
    if key_resp_8.keys in ['', [], None]:  # No response was made
        key_resp_8.keys = None
    thisExp.addData('key_resp_8.keys',key_resp_8.keys)
    if key_resp_8.keys != None:  # we had a response
        thisExp.addData('key_resp_8.rt', key_resp_8.rt)
        thisExp.addData('key_resp_8.duration', key_resp_8.duration)
    thisExp.nextEntry()
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if routineForceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-5.000000)
    # Run 'End Experiment' code from code
    lq.close()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win, inputs=inputs)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, inputs=None, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    inputs : dict
        Dictionary of input devices by name.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # shut down eyetracker, if there is one
    if inputs is not None:
        if 'eyetracker' in inputs and inputs['eyetracker'] is not None:
            inputs['eyetracker'].setConnectionState(False)
    logging.flush()


def quit(thisExp, win=None, inputs=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    inputs : dict
        Dictionary of input devices by name.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    if inputs is not None:
        if 'eyetracker' in inputs and inputs['eyetracker'] is not None:
            inputs['eyetracker'].setConnectionState(False)
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    inputs = setupInputs(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win, 
        inputs=inputs
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win, inputs=inputs)
