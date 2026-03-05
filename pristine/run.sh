#!/bin/bash

stuff=`ls | grep ".yml"`

for thing in $stuff
do  
    ptyrad run --params_path $thing
done

#ptyrad run --params_path N30b=.1.yml
