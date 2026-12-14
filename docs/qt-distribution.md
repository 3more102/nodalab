# Publishing builds with PyQt6

The macOS and Windows build scripts copy the license texts for PyQt6,
PyQt6-sip and the Qt runtime from the build environment. They record the exact
package versions and source locations. On macOS the notice is also at the
top level of the DMG. On Windows it is inside the installed application and the
portable ZIP. CI provides a separate notice file to publish next to the binaries.

1. Build from a clean, published Git revision so recipients can obtain the
   application source and its build scripts at the revision named in the notice.
2. Verify that the listed upstream archives correspond to the bundled binaries.
   If a dependency was patched or rebuilt, make the exact sources, patches and
   applicable build scripts available. Keep those sources accessible while
   distributing the binaries.
3. Put the source directions next to the binary download links. On Windows,
   publish the generated `source-and-licenses.txt` file. On macOS, copy
   `Contents/Resources/Licenses/README.txt` from the app and publish it alongside
   the DMG. Include the source directions in the release notes.

The Debian package uses the distribution's `python3-pyqt6` package. It does not
copy Qt or PyQt6 into the DEB. The build provenance and applicable license terms
for published Debian builds should also appear in the release notes.

[PyQt licensing](https://www.riverbankcomputing.com/software/pyqt/intro/) ·
[GNU GPLv3, section 6](https://www.gnu.org/licenses/gpl-3.0.html#section6) ·
[Qt LGPL obligations](https://www.qt.io/licensing/open-source-lgpl-obligations)
