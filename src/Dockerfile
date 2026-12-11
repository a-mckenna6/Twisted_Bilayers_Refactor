FROM python:3.12-slim

# "python3-tk" is needed for interactive plotting with matplotlib.pyplot.show()
# make sure to set the matplotlib backend with: matplotlib.use('TkAgg') 
RUN apt-get update && apt-get install -y \
  python3-tk \
  && rm -rf /var/lib/apt/lists/*

# The rest of these programs are needed for LaTeX and computer modern fonts
RUN apt-get update && apt-get install -y \
  texlive-latex-base \
  texlive-latex-recommended \
  texlive-fonts-recommended \
  texlive-fonts-extra \
  dvipng \
  cm-super \
  && rm -rf /var/lib/apt/lists/*

# Upgrading pip is necessary for installing modules 
RUN pip install --upgrade pip

# Set the working directory 
WORKDIR /app/Twisted_Bilayers

# Install the required python packages in the container
COPY 02_Source/requirements.txt Twisted_Bilayers/02_Source/requirements.txt 
RUN pip install -r Twisted_Bilayers/02_Source/requirements.txt 

# Install the "Twisted_Bilayers" module in python  
COPY 02_Source/Twisted_Bilayers/ /app/Twisted_Bilayers/02_Source/Twisted_Bilayers
COPY pyproject.toml /app/Twisted_Bilayers 
RUN pip install -e /app/Twisted_Bilayers 

# Install an LSP server in the container 
RUN pip install pyright[nodejs]
# RUN pip install basedpyright # alternatively 

# These are the default uid and gid if no "--build-arg" flags are passed to docker 
ARG UID=1000
ARG GID=100

# Create a group with gid "GID" 
RUN set -eux; \
  # Handle group
  GROUP_NAME=$(getent group $GID | cut -d: -f1 || true); \
  if [ -z "$GROUP_NAME" ]; then \
    GROUP_NAME=group; \
    groupadd -g $GID $GROUP_NAME; \
  fi

# Create a user with uid "UID" 
RUN set -eux; \
  USER_NAME=$(getent passwd $UID | cut -d: -f1 || true); \
  if [ -z "$USER_NAME" ]; then \
    USER_NAME=user; \
    useradd -m -u $UID -g $GID -s /bin/bash $USER_NAME; \
  fi

# Change the user 
USER $UID:$GID

