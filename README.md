
About this fork ("Meld 2.0")
============================

**This is an unofficial fork of [Meld](https://meld.app/).** It is not
affiliated with or endorsed by the Meld project or GNOME, and "2.0" is this
fork's own label, not a Meld release number. For official Meld, see
https://gitlab.gnome.org/GNOME/meld.

The fork is based on Meld's stable `meld-3-24` branch (GTK 3) and adds:

* **Folder comparisons:** "Missing on Left" and "Missing on Right" options in
  the file filter menu, to hide files that exist on only one side.
* **Push only the selected lines:** with lines selected, pushing a change
  (Alt+Left/Right, or the arrow in the gutter) copies only those lines, as
  Beyond Compare's "Copy to Right" does. Without a selection, pushing works
  as before.
* **Fold unchanged lines:** a header bar toggle that hides identical
  stretches of the files, keeping a few lines of context around each change.
  Click a "N identical lines" marker to show those lines. The number of
  context lines is set in Preferences → Editor.
* **Drop to replace a side:** drop a file (file comparisons) or folder
  (folder comparisons) on a pane's header bar to replace that side. The
  comparison being replaced is kept in the recent comparisons.
* **Swap panes button** between the two panes' header bars.
* Its own name, application ID (`local.meld2.Meld`) and logo, so it can be
  used alongside an installed Meld without the two mixing.

To run it from the source tree, see "Running" below; in short,
`bin/meld file1 file2` or `bin/meld folder1 folder2`.

Like Meld, this fork is licensed under the GPL v2 or later; see `COPYING`.
The original Meld README follows.


About Meld
==========

Meld is a visual diff and merge tool targeted at developers. Meld helps you
compare files, directories, and version controlled projects. It provides
two- and three-way comparison of both files and directories, and supports
many version control systems including Git, Mercurial, Bazaar, CVS and Subversion.

Meld helps you review code changes, understand patches, and makes enormous
merge conflicts slightly less painful.

Meld is licensed under the GPL v2 or later.


Requirements
------------

* Python 3.10
* pycairo (Python3 bindings for cairo without GObject layer)
* PyGObject 3.38 (Python3 bindings for GObject introspection)
* gsettings-desktop-schemas

And following packages with GObject introspection:

* GLib 2.66
* Pango
* PangoCairo
* GTK+ 3.24
* GtkSourceView 4.0


Build requirements
------------------

* Python 3.10
* Meson 1.11
* Ninja
* gettext
* GLib 2.66 and its development utilities such as `glib-compile-schemas`

For Windows build requirements, see `mingw-dist` section of `.gitlab-ci.yml`


Running
-------

You *do not* need to build Meld in order to run it. Meld can be run directly
from this source directory by running:

```sh
$ bin/meld
```

Unix users should get Meld from their distribution package manager, or from
[Flathub](https://flathub.org/).

Windows users should download the provided MSIs on the
[Meld home page](https://meld.app/).

OSX users can install Meld using Homebrew (or Macports, Fink, etc.), or there
are unofficial native builds available from the
[Meld for OSX](https://yousseb.github.io/meld/) project.


Building
--------

Meld uses [meson](https://mesonbuild.com/) build system. Use the following
commands to build Meld from the source directory:

```sh
$ meson setup _build
$ cd _build
$ ninja
```

You can then install Meld system-wide by running:

```sh
$ ninja install
```

For building a Windows version, the `.gitlab-ci.yml` script is the most
reliable reference.


Developing
----------

It's easy to get started developing Meld. From a git checkout, just run
`bin/meld`.

You'll need to have installed everything listed in the Requirements section
above, and also GLib development tools (for `glib-compile-resources`).

We also support development using Flatpak via GNOME Builder. At the Builder
"Clone..." dialog, enter https://gitlab.gnome.org/GNOME/meld.git, and the
default build + run development flow using Flatpak should work.


Contributing
------------

Meld uses GNOME's GitLab to track bugs, and user questions and development
discussions happen on the Meld mailing list. The development team is small,
and new contributors are always welcome!

List of issues: https://gitlab.gnome.org/GNOME/meld/issues

Support forum:  https://discourse.gnome.org/tag/meld



Links
-----

Home page:      https://meld.app/

Documentation:  https://meld.app/help/

Wiki:           https://gitlab.gnome.org/GNOME/meld/-/wikis/home
