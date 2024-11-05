import { FunctionComponent } from "preact";
import { useEffect, useState } from "preact/hooks";

const Modelines: FunctionComponent = () => {
    const [indentWidth, setIndentWidth] = useState("");
    const [indentWidthCustom, setIndentWidthCustom] = useState("");
    const [tabWidth, setTabWidth] = useState("");
    const [tabWidthCustom, setTabWidthCustom] = useState("");
    const [doExpand, setDoExpand] = useState("");
    const [commentType, setCommentType] = useState("");

    function getModes() {
        // var indentWidth = document.querySelector(
        //     "input[name='indentWidth']:checked",
        // )?.value;
        // var indentWidthCustom = document.querySelector(
        //     "input[id='iwCustom']",
        // )?.value;
        // var tabWidth = document.querySelector(
        //     "input[name='tabWidth']:checked",
        // )?.value;
        // var tabWidthCustom = document.querySelector(
        //     "input[id='twCustom']",
        // )?.value;
        // var doExpand = document.querySelector(
        //     "input[name='doExpand']:checked",
        // )?.value;

        // var commentType = document.querySelector(
        //     "input[name='commentType']:checked",
        // )?.value;

        var topEntry = document.getElementById("topEntry");
        var botEntry = document.getElementById("botEntry");

        var topMode = "";
        var topModeLast = "";
        var botMode = "";
        var botModePfx = "";
        var botModeLast = "";
        var eolComment = true;

        var emacsModes = new Array();
        var vimModes = new Array();
        var jEditModes = new Array();

        switch (commentType) {
            case "c":
                topMode += "/*";
                topModeLast = " */";
                botMode += "/*\n";
                botModePfx = " *";
                botModeLast = " */\n";
                eolComment = false;
                break;
            case "c++":
                topMode += "//";
                botModePfx = "//";
                break;
            case "script":
                topMode += "#";
                botModePfx = "#";
                break;
            case "xml":
                topMode += "<!--";
                botMode += "<!--";
                botModePfx = " ";
                botModeLast = "-->";
                eolComment = false;
                break;
            case "sql":
                topMode = "--";
                botModePfx = "--";
                break;
            case "vb":
                topMode = "'";
                botModePfx = "'";
                break;
            case "basic":
                topMode = "REM";
                botModePfx = "REM";
                break;
        }

        if (eolComment) {
            botMode += botModePfx + "\n";
            botModeLast = botModePfx + "\n";
        }

        topMode += " ";

        botMode +=
            botModePfx +
            " Editor modelines  -  https://www.wireshark.org/tools/modelines.html\n" +
            botModePfx +
            "\n";

        switch (indentWidth) {
            case "2":
            case "4":
            case "8":
                emacsModes.push("c-basic-offset: " + indentWidth);
                vimModes.push("shiftwidth=" + indentWidth);
                jEditModes.push("indentSize=" + indentWidth);
                break;
            case "-2":
                if (indentWidthCustom.length > 0) {
                    emacsModes.push("c-basic-offset: " + indentWidthCustom);
                    vimModes.push("shiftwidth=" + indentWidthCustom);
                    jEditModes.push("indentSize=" + indentWidthCustom);
                }
                break;
        }

        switch (tabWidth) {
            case "2":
            case "4":
            case "8":
                emacsModes.push("tab-width: " + tabWidth);
                vimModes.push("tabstop=" + tabWidth);
                jEditModes.push("tabSize=" + tabWidth);
                break;
            case "-2":
                if (tabWidthCustom.length > 0) {
                    emacsModes.push("tab-width: " + tabWidthCustom);
                    vimModes.push("tabstop=" + tabWidthCustom);
                    jEditModes.push("tabSize=" + tabWidthCustom);
                }
                break;
        }

        switch (doExpand?.toLowerCase()) {
            case "yes":
                emacsModes.push("indent-tabs-mode: nil");
                vimModes.push("expandtab");
                jEditModes.push("noTabs=true");
                break;
            case "no":
                emacsModes.push("indent-tabs-mode: t");
                vimModes.push("noexpandtab");
                jEditModes.push("noTabs=false");
                break;
        }

        if (emacsModes.length > 0) {
            topMode += emacsModes.join("; ") + "\n";
            emacsModes.push("");
            emacsModes.unshift("");
            botMode +=
                botModePfx +
                " Local variables:" +
                emacsModes.join("\n" + botModePfx + " ") +
                "End:\n" +
                botModePfx +
                "\n";
        }

        if (vimModes.length > 0) {
            var vimMode =
                botModePfx + " vi: set " + vimModes.join(" ") + ":\n";
            topMode += vimMode;
            botMode += vimMode;
        }

        if (jEditModes.length > 0) {
            var jEditMode =
                botModePfx + " :" + jEditModes.join(":") + ":\n";
            topMode += jEditMode;
            botMode += jEditMode;
        }

        topEntry && (topEntry.innerHTML = topMode + topModeLast);
        botEntry && (botEntry.innerHTML = botMode + botModeLast);
    }

    useEffect(() => {
        getModes();
    }, [indentWidth, indentWidthCustom, tabWidth, tabWidthCustom, doExpand, commentType])

    function setModes(indentWidth, tabWidth, doExpand, commentType) {
        switch (indentWidth) {
            case 2:
            case 4:
            case 8:
                $("#iw" + indentWidth.toString()).attr(
                    "checked",
                    "checked",
                );
                break;
            default:
                $("#iwDontCare").attr("checked", "checked");
                break;
        }

        switch (tabWidth) {
            case 2:
            case 4:
            case 8:
                $("#tw" + tabWidth.toString()).attr("checked", "checked");
                break;
            default:
                $("#twDontCare").attr("checked", "checked");
                break;
        }

        switch (doExpand) {
            case "Yes":
            case "No":
                $("#de" + doExpand).attr("checked", "checked");
                break;
            default:
                $("#deDontCare").attr("checked", "checked");
                break;
        }

        switch (commentType) {
            case "C":
            case "CPP":
            case "Script":
            case "Sql":
            case "VB":
            case "XML":
                $("#ct" + commentType).attr("checked", "checked");
                break;
        }

        getModes();
    }


    return (
        <section id="modelines">
            <h2>Editor Modeline Generator</h2>
            <h3>Note</h3>
            <p>
                This page predates tools like
                <a href="https://clang.llvm.org/docs/ClangFormat.html"
                >clang-format</a>,
                <a href="https://editorconfig.org/">EditorConfig</a>, and other
                formatters and is here for historical interest.
                <a href="https://gitlab.com/wireshark/wireshark/-/issues/17253"
                >You're probably better off using something else.</a>
            </p>

            <p>
                Suppose you have some code which may be editied by people with
                different text editors and coding style preferences. As discussed by <a
                    href="http://www.jwz.org/doc/tabs-vs-spaces.html"
                >Jamie Zawinski</a>, indentation width, tab width, and indentation behavior can vary
                widely and can often be a religious (and in the case of Python,
                sanity) issue.
            </p>

            <p>
                Some editors are nice enough to let you configure indentation and
                tab behavior
                <em>inside the file you're editing</em>. This feature has many
                different names, such as "modelines," "buffer-local properties", or
                "file variables". We use the term "modline" here.
            </p>

            <p>
                The form below lets you create modeline blurbs that you can copy and
                paste into the file you're editing. Simply select the settings you
                would like to apply, then copy and paste. You can also create
                modelines from a set of existing coding styles below.
            </p>

            <form method="POST">
                <h4>How wide should each indentation level be?</h4>

                <ul class="list-unstyled">
                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="indentWidth"
                                id="iwDontCare"
                                value="-1"
                                onChange={(e) => setIndentWidth(e.target.value)}
                            />
                            I don't care
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="indentWidth"
                                id="iw2"
                                value="2"
                                onChange={(e) => setIndentWidth(e.target.value)}
                            />
                            2
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="indentWidth"
                                id="iw4"
                                value="4"
                                onChange={(e) => setIndentWidth(e.target.value)}
                            />
                            4
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="indentWidth"
                                id="iw8"
                                value="8"
                                onChange={(e) => setIndentWidth(e.target.value)}
                            />
                            8
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="indentWidth"
                                id="iwFreak"
                                value="-2"
                                onChange={(e) => setIndentWidth(e.target.value)}
                            />
                            I am a freak with special needs:
                        </label>
                        <input
                            type="text"
                            name="customIndentWidth"
                            id="iwCustom"
                            size="4"
                            onChange={(e) => setIndentWidth(e.target.value)}
                            onKeyUp={(e) => setIndentWidth(e.target.value)}
                        />
                    </li>
                </ul>

                <h4>
                    A <a href="http://en.wikipedia.org/wiki/Tab_key"
                    >horizontal tab</a>
                    character (U+0009) should advance the cursor to the next multiple
                    of...
                </h4>

                <ul class="list-unstyled">
                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="tabWidth"
                                id="twDontCare"
                                value="-1"
                                onChange={(e) => setTabWidth(e.target.value)}
                            />
                            I don't care
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="tabWidth"
                                id="tw2"
                                value="2"
                                onChange={(e) => setTabWidth(e.target.value)}
                            />
                            2
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="tabWidth"
                                id="tw4"
                                value="4"
                                onChange={(e) => setTabWidth(e.target.value)}
                            />
                            4
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="tabWidth"
                                id="tw8"
                                value="8"
                                onChange={(e) => setTabWidth(e.target.value)}
                            />
                            8
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="tabWidth"
                                id="twFreak"
                                value="-2"
                                onChange={(e) => setTabWidth(e.target.value)}
                            />
                            I am a freak with special needs:
                        </label>
                        <input
                            type="text"
                            name="customTabWidth"
                            id="twCustom"
                            size="4"
                            onChange={(e) => setTabWidth(e.target.value)}
                            onKeyUp={(e) => setTabWidth(e.target.value)}
                        />
                    </li>
                </ul>

                <h4>
                    Should tab characters be replaced with an equivalent number of
                    spaces?
                </h4>

                <ul class="list-unstyled">
                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="doExpand"
                                id="deDontCare"
                                value="dontcare"
                                onChange={(e) => setDoExpand(e.target.value)}
                            />
                            I don't care
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="doExpand"
                                id="deYes"
                                value="yes"
                                onChange={(e) => setDoExpand(e.target.value)}
                            />
                            Yes
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="doExpand"
                                id="deNo"
                                value="no"
                                onChange={(e) => setDoExpand(e.target.value)}
                            />
                            No
                        </label>
                    </li>
                </ul>

                <h4>What comment characters do you require?</h4>

                <ul class="list-unstyled">
                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctC"
                                value="c"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                        /* */ (C-style)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctCPP"
                                value="c++"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                        // (C++-style)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctScript"
                                value="script"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                            # (Most scripting languages)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctXml"
                                value="xml"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                            &lt;!-- --&gt; (XML)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctSql"
                                value="sql"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                            -- (SQL)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctVB"
                                value="vb"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                            ' (Microsoft Visual Basic)
                        </label>
                    </li>

                    <li>
                        <label class="radio-inline">
                            <input
                                type="radio"
                                name="commentType"
                                id="ctBasic"
                                value="basic"
                                onChange={(e) => setCommentType(e.target.value)}
                            />
                            REM (Surely you jest?)
                        </label>
                    </li>
                </ul>

                <h2>Top Modeline</h2>
                Place this at the beginning of your file:<br />
                <textarea rows="4" cols="72" id="topEntry"> </textarea>

                <h2>Bottom Modeline</h2>
                Place this at the end of your file:<br />
                <textarea rows="12" cols="72" id="botEntry"> </textarea>
            </form>

            <h2>Official Coding Standards</h2>

            <table id="codingstyles" class="shaded">
                <thead>
                    <tr>
                        <th>Coding Standard</th>
                        <th>Indentation Width</th>
                        <th>Tab Width</th>
                        <th>Tab Key Makes</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td
                        ><a href="http://www.python.org/dev/peps/pep-0008/"
                        >Python</a></td>
                        <td>4</td>
                        <td>?</td>
                        <td>Spaces</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="http://lxr.linux.no/source/Documentation/CodingStyle"
                        >Linux</a></td>
                        <td>8</td>
                        <td>8</td>
                        <td>Tabs</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="http://java.sun.com/docs/codeconv/html/CodeConventions.doc3.html#262"
                        >Java</a></td>
                        <td>4</td>
                        <td>8</td>
                        <td>?</td>
                    </tr>
                    <tr>
                        <td>Microsoft Visual C++</td>
                        <td>4</td>
                        <td>4</td>
                        <td>Tabs</td>
                    </tr>
                    <tr>
                        <td>Microsoft Visual C#</td>
                        <td>4</td>
                        <td>4</td>
                        <td>Spaces</td>
                    </tr>
                    <tr>
                        <td>Microsoft Visual Basic</td>
                        <td>4</td>
                        <td>4</td>
                        <td>Spaces</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="https://connect.microsoft.com/VisualStudio/feedback/ViewFeedback.aspx?FeedbackID=517188"
                        >Microsoft Visual Studio 2010</a></td>
                        <td>4</td>
                        <td>4</td>
                        <td>Tabs</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="http://www.perl.com/doc/manual/html/pod/perlstyle.html"
                        >Perl</a></td>
                        <td>4</td>
                        <td>?</td>
                        <td>?</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="http://framework.zend.com/manual/en/coding-standard.php-file-formatting.html"
                        >PHP (Zend)</a></td>
                        <td>4</td>
                        <td>?</td>
                        <td>Spaces</td>
                    </tr>
                    <tr>
                        <td
                        ><a
                            href="http://www.caliban.org/ruby/rubyguide.shtml#indentation"
                        >Ruby</a></td>
                        <td>2</td>
                        <td>?</td>
                        <td>Spaces</td>
                    </tr>
                </tbody>
            </table>

            <h2>Editor Modeline Documentation</h2>

            <ul class="item-list">
                <li>
                    <a
                        href="http://www.gnu.org/software/emacs/manual/html_node/emacs/File-Variables.html#File-Variables"
                    >Emacs</a>
                </li>
                <li>
                    <a href="http://www.jedit.org/users-guide/buffer-local.html"
                    >jEdit</a>
                </li>
                <li>
                    <a
                        href="http://community.activestate.com/forum/komode-modeline-support-komodo"
                    >Komodo</a>
                </li>
                <li>
                    <a href="http://vimdoc.sourceforge.net/htmldoc/usr_21.html#21.6"
                    >vim</a>
                </li>
            </ul>

            <p>
                Visual Studio modeline support is available via the
                <a href="http://code.google.com/p/extabsettings/"
                >exTabSettings addin</a>.
            </p>

            <p>
                Most of the editor- and language-specific information was gathered
                from a hastily done survey. If you have corrections, please
                <a href="https://bugs.wireshark.org/">open a bug</a>.
            </p>

            <p>
                The generator doesn't address braces and other styling issues. This
                is on purpose.
            </p>

            <h2>Links</h2>

            <ul class="item-list">
                <li>
                    <a href="http://astyle.sourceforge.net/">Artistic Style</a>, a
                    source code formatter
                </li>
                <li>
                    <a href="http://uncrustify.sourceforge.net/">Uncrustify</a>, a
                    richly-featured source code beautifier
                </li>
                <li>
                    <a href="http://universalindent.sourceforge.net/"
                    >Universal Indent</a>, a source code formatter GUI
                </li>
                <li>
                    <a
                        href="http://stackoverflow.com/questions/621865/why-does-visual-studio-use-different-indentation-settings-for-c-and-for-c"
                    >Why does Visual Studio use different indentation settings
                        for C# and for C++?</a>
                </li>
                <li>
                    <a href="http://blogs.msdn.com/brada/articles/361363.aspx"
                    >Design Guidelines, Managed code and the .NET Framework</a>
                </li>
                <li>
                    <a
                        href="http://craigrandall.net/archives/2006/09/ruby-coding-stds-etc/"
                    >Ruby coding conventions, standards and best practices</a>
                </li>
                <li>
                    <a href="http://codinghorror.com/blog/archives/001254.html"
                    >Death to the Space Infidels!</a>
                </li>
            </ul>
        </section>
    )
}

export default Modelines