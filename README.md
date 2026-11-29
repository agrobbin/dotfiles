# dotfiles

Configuration files for Homebrew, Zsh, Git, Rubygems, Sublime Text, and more.

## Homebrew

[Install Homebrew](https://brew.sh/#install)

```sh
brew bundle --file=`pwd`/homebrew/Brewfile
```

## Zsh

```sh
ln -s `pwd`/zsh/zprofile ~/.zprofile
```

## Git

```sh
ln -s `pwd`/git/gitconfig $(brew --prefix)/etc/gitconfig
ln -s `pwd`/git/gitignore_global ~/.gitignore_global
```

## Rubygems

```sh
ln -s `pwd`/rubygems/gemrc ~/.gemrc
```

## Sublime Text

```sh
ln -s `pwd`/sublimetext/Default\ \(OSX\).sublime-keymap ~/Library/Application\ Support/Sublime\ Text/Packages/User/.
ln -s `pwd`/sublimetext/Package\ Control.sublime-settings ~/Library/Application\ Support/Sublime\ Text/Packages/User/.
ln -s `pwd`/sublimetext/Preferences.sublime-settings ~/Library/Application\ Support/Sublime\ Text/Packages/User/.
ln -s `pwd`/sublimetext/Ruby\ Haml.sublime-settings ~/Library/Application\ Support/Sublime\ Text/Packages/User/.
```

## Claude

```sh
ln -s `pwd`/claude/CLAUDE.md ~/.claude/.
ln -s `pwd`/claude/settings.json ~/.claude/.
ln -s `pwd`/claude/statusline-command.sh ~/.claude/.
ln -s `pwd`/claude/skills ~/.claude/skills
ln -s `pwd`/claude/rules ~/.claude/rules
```
