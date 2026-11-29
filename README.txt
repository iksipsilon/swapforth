  Storing programs

  You're right, there are no blocks: BLOCK, LIST, LOAD, UPDATE and FLUSH don't exist. Forth's
  file words, such as OPEN-FILE, aren't there either. You keep programs in ordinary text
  files, and nothing you type at the prompt is saved as a program.

  1. Keep a text editor open in a second terminal and save your code there, for example as
     hello.fs:
  forth
  \ my program
  [DEFINED] -hello [IF] -hello [THEN]
  marker -hello

  : hello  ." Hello!" ;
  2. Start the simulator from the same directory with ./sim.py hello.fs, or load the file
     from the prompt with #include hello.fs.
  3. After each change, save the file and run #include hello.fs again.

  - The two lines under the comment are optional. They work like fig-FORTH's FORGET: each
    reload first removes the file's old definitions and anything you defined after them.
    Without them, reloading still works, but you get warning: refining HELLO and the old
    versions stay in memory.
  - Write [IF], [ELSE] and [THEN] in capitals. If the condition is false and you write
    [then], SwapForth never sees the end and silently skips everything after it. If that
    happens, type [THEN], or use #bye to quit. This is an upstream bug.
  - To split a program across files, put include other.fs on its own line inside a file,
    without the #. At the prompt, you do need the #.
  - To reuse something you typed earlier, press the Up arrow. Your history is kept between
    sessions in ~/.swapforthhist, but it's not a replacement for saving your code in a file.
