

# Completion script for the `venvs` command

_venvs_complete(){
    local cur prev

    COMPREPLY=()
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"

    local commands="create activate deactivate delete list link help"

    if [[ ${COMP_CWORD} -eq 1 ]]; then
        COMPREPLY=( $(compgen -W "$commands" -- "$cur") )
    elif [[ ${COMP_CWORD} -eq 2  &&  "${prev}" == "activate" || "${prev}" == "delete" || "${prev}" == "link" ]]; then
        local venvs=$(venvs list 2>/dev/null);
        COMPREPLY=( $(compgen -W "$venvs" -- "$cur") )
    fi

    return 0
}
complete -F _venvs_complete venvs


